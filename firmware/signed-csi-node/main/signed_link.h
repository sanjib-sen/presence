/**
 * @file signed_link.h
 * @brief Per-board packet authentication and receiver challenges (project addition).
 *
 * Every UDP packet the board sends gets a 72-byte trailer:
 *
 *   off  size  field
 *     0     4  magic "SIG1"
 *     4     1  node_id
 *     5     1  trailer version (1)
 *     6     1  mode the board is in: 0 normal, 1 fast sampling (see below)
 *     7     1  reserved (0)
 *     8     4  session_id   } copied from the receiver's latest valid challenge
 *    12     4  window_id    } (all zero until the first challenge arrives)
 *    16    16  nonce        }
 *    32     4  boot_id      random per boot
 *    36     4  counter      packets sent since boot
 *    40    32  HMAC-SHA-256(key, payload || trailer[0..40))
 *
 * The receiver sends a challenge to UDP port SIGNED_LINK_CHAL_PORT:
 *
 *     0     4  magic "CHL1"
 *     4     1  node_id
 *     5     1  mode: 0 normal, 1 fast sampling
 *     6     1  router signal strength in dBm (signed), used only in fast sampling
 *     7     1  reserved (0)
 *     8     4  session_id
 *    12     4  window_id
 *    16    16  nonce
 *    32    32  HMAC-SHA-256(key, challenge[0..32))
 *
 * Fast sampling: the board may only process 50 frames per second. Normally these
 * are whatever frames it hears (the router and other stations). While fast sampling
 * is on, frames whose signal strength is more than SIGNED_LINK_FAST_RSSI_TOL dB away
 * from the router's are dropped BEFORE that limit, so all 50 slots go to router frames.
 * The mode is set by each challenge (so it is authenticated) and switches itself off
 * SIGNED_LINK_FAST_HOLD_MS after the last challenge that asked for it.
 *
 * A challenge is adopted only if its HMAC is valid for this board's key, it names
 * this node, and (within one session) its window_id is newer than the current one.
 * All integers are little-endian.
 */
#ifndef SIGNED_LINK_H
#define SIGNED_LINK_H

#include <stddef.h>
#include <stdint.h>

#define SIGNED_LINK_TRAILER_LEN 72
#define SIGNED_LINK_CHAL_LEN    64
#define SIGNED_LINK_CHAL_PORT   5007
#define SIGNED_LINK_FAST_RSSI_TOL 4
#define SIGNED_LINK_FAST_HOLD_MS  3000

/** Start the link: store the key and start the challenge listener. Returns 0 on success. */
int signed_link_init(const uint8_t key[32], uint8_t node_id);

/** 1 if packets are being signed (a key was provided). */
int signed_link_enabled(void);

/**
 * Copy `data` into `out` and append the signed trailer.
 * Returns the new length, or -1 if `out_cap` is too small.
 */
int signed_link_wrap(const uint8_t *data, size_t len, uint8_t *out, size_t out_cap);

/**
 * 1 if fast sampling is on and a frame with this signal strength should be dropped
 * (it is not from the router). Safe to call from the Wi-Fi CSI callback.
 */
int signed_link_fast_drop(int8_t rssi);

#endif /* SIGNED_LINK_H */
