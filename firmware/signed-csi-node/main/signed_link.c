/**
 * @file signed_link.c
 * @brief Per-board packet authentication and receiver challenges (project addition).
 *
 * See signed_link.h for the wire format.
 */

#include "signed_link.h"

#include <string.h>
#include "esp_log.h"
#include "esp_random.h"
#include "esp_timer.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "lwip/sockets.h"
#include "mbedtls/md.h"

static const char *TAG = "signed_link";

static uint8_t  s_key[32];
static uint8_t  s_node_id;
static int      s_enabled;
static uint32_t s_boot_id;
static uint32_t s_counter;

/* Latest valid challenge, guarded by s_lock (read by every send). */
static portMUX_TYPE s_lock = portMUX_INITIALIZER_UNLOCKED;
static uint32_t s_session;
static uint32_t s_window;
static uint8_t  s_nonce[16];
static uint32_t s_adopted;

/* Fast sampling (set by challenges, expires by itself). Written by the challenge task, read by the CSI callback. */
static volatile int64_t s_fast_until_us;
static volatile int8_t  s_fast_rssi;

static void put_u32(uint8_t *p, uint32_t v)
{
    p[0] = v; p[1] = v >> 8; p[2] = v >> 16; p[3] = v >> 24;
}

static uint32_t get_u32(const uint8_t *p)
{
    return p[0] | (p[1] << 8) | (p[2] << 16) | ((uint32_t)p[3] << 24);
}

/* HMAC-SHA-256 over two consecutive parts. */
static int hmac2(const uint8_t *a, size_t alen, const uint8_t *b, size_t blen, uint8_t mac[32])
{
    const mbedtls_md_info_t *md = mbedtls_md_info_from_type(MBEDTLS_MD_SHA256);
    mbedtls_md_context_t ctx;
    mbedtls_md_init(&ctx);
    int rc = mbedtls_md_setup(&ctx, md, 1);
    if (rc == 0) rc = mbedtls_md_hmac_starts(&ctx, s_key, sizeof(s_key));
    if (rc == 0 && alen) rc = mbedtls_md_hmac_update(&ctx, a, alen);
    if (rc == 0 && blen) rc = mbedtls_md_hmac_update(&ctx, b, blen);
    if (rc == 0) rc = mbedtls_md_hmac_finish(&ctx, mac);
    mbedtls_md_free(&ctx);
    return rc;
}

/* Constant-time comparison, so timing does not reveal how much of a MAC matched. */
static int mac_equal(const uint8_t *x, const uint8_t *y, size_t n)
{
    uint8_t d = 0;
    for (size_t i = 0; i < n; i++) d |= x[i] ^ y[i];
    return d == 0;
}

static void challenge_task(void *arg)
{
    int sock = socket(AF_INET, SOCK_DGRAM, IPPROTO_UDP);
    struct sockaddr_in addr = {
        .sin_family = AF_INET,
        .sin_port = htons(SIGNED_LINK_CHAL_PORT),
        .sin_addr.s_addr = htonl(INADDR_ANY),
    };
    if (sock < 0 || bind(sock, (struct sockaddr *)&addr, sizeof(addr)) < 0) {
        ESP_LOGE(TAG, "challenge socket failed: errno %d", errno);
        if (sock >= 0) close(sock);
        vTaskDelete(NULL);
        return;
    }
    ESP_LOGI(TAG, "listening for challenges on UDP %d", SIGNED_LINK_CHAL_PORT);

    uint8_t buf[SIGNED_LINK_CHAL_LEN + 8];
    uint8_t mac[32];
    uint32_t rejected = 0;
    for (;;) {
        int n = recvfrom(sock, buf, sizeof(buf), 0, NULL, NULL);
        if (n != SIGNED_LINK_CHAL_LEN || memcmp(buf, "CHL1", 4) != 0 || buf[4] != s_node_id) {
            rejected++;
            continue;
        }
        if (hmac2(buf, 32, NULL, 0, mac) != 0 || !mac_equal(mac, buf + 32, 32)) {
            if ((++rejected % 20) == 1) ESP_LOGW(TAG, "challenge with bad MAC rejected (%lu)", (unsigned long)rejected);
            continue;
        }
        uint32_t session = get_u32(buf + 8), window = get_u32(buf + 12);
        int adopt;
        portENTER_CRITICAL(&s_lock);
        /* A new session (receiver restart) is accepted; within a session the window must advance. */
        adopt = (session != s_session) || (window > s_window);
        if (adopt) {
            s_session = session;
            s_window = window;
            memcpy(s_nonce, buf + 16, 16);
        }
        portEXIT_CRITICAL(&s_lock);
        if (adopt) {
            if (buf[5] == 1) {
                if (s_fast_until_us == 0) ESP_LOGI(TAG, "fast sampling ON (router rssi %d)", (int)(int8_t)buf[6]);
                s_fast_rssi = (int8_t)buf[6];
                s_fast_until_us = esp_timer_get_time() + (int64_t)SIGNED_LINK_FAST_HOLD_MS * 1000;
            } else {
                if (s_fast_until_us != 0) ESP_LOGI(TAG, "fast sampling OFF");
                s_fast_until_us = 0;
            }
        }
        if (adopt && (++s_adopted == 1 || s_adopted % 300 == 0)) {
            ESP_LOGI(TAG, "challenge adopted: session %lu window %lu (%lu so far)",
                     (unsigned long)session, (unsigned long)window, (unsigned long)s_adopted);
        }
    }
}

int signed_link_init(const uint8_t key[32], uint8_t node_id)
{
    memcpy(s_key, key, sizeof(s_key));
    s_node_id = node_id;
    s_boot_id = esp_random();
    s_enabled = 1;
    if (xTaskCreate(challenge_task, "sig_chal", 4096, NULL, 5, NULL) != pdPASS) {
        ESP_LOGE(TAG, "could not start challenge task");
        return -1;
    }
    ESP_LOGI(TAG, "signing enabled for node %u (boot id %08lx)", node_id, (unsigned long)s_boot_id);
    return 0;
}

int signed_link_enabled(void)
{
    return s_enabled;
}

static int fast_active(void)
{
    int64_t until = s_fast_until_us;
    return until != 0 && esp_timer_get_time() < until;
}

int signed_link_fast_drop(int8_t rssi)
{
    if (!s_enabled || !fast_active()) return 0;
    int d = (int)rssi - (int)s_fast_rssi;
    return d > SIGNED_LINK_FAST_RSSI_TOL || d < -SIGNED_LINK_FAST_RSSI_TOL;
}

int signed_link_wrap(const uint8_t *data, size_t len, uint8_t *out, size_t out_cap)
{
    if (len + SIGNED_LINK_TRAILER_LEN > out_cap) return -1;
    memcpy(out, data, len);
    uint8_t *t = out + len;
    memcpy(t, "SIG1", 4);
    t[4] = s_node_id;
    t[5] = 1;
    t[6] = fast_active() ? 1 : 0;
    t[7] = 0;
    portENTER_CRITICAL(&s_lock);
    put_u32(t + 8, s_session);
    put_u32(t + 12, s_window);
    memcpy(t + 16, s_nonce, 16);
    uint32_t counter = ++s_counter;
    portEXIT_CRITICAL(&s_lock);
    put_u32(t + 32, s_boot_id);
    put_u32(t + 36, counter);
    if (hmac2(out, len, t, 40, t + 40) != 0) return -1;
    return (int)(len + SIGNED_LINK_TRAILER_LEN);
}
