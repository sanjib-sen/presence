#!/bin/bash
# Cognitum Seed — Trust Certificate Installer (macOS / Linux)
#
# Installs the Cognitum CA certificate so browsers trust your
# Cognitum Seed device without security warnings.
#
# One-time setup. After installing, all Cognitum devices are trusted.

set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
CA_CERT="$DIR/cognitum-ca.pem"

echo ""
echo "  Cognitum Seed — Trust Certificate Installer"
echo "  ============================================"
echo ""
echo "  This installs the Cognitum CA certificate so your browser"
echo "  trusts your Cognitum Seed device without security warnings."
echo ""
echo "  The certificate is name-constrained and can ONLY sign"
echo "  certificates for Cognitum devices (169.254.x.x and .local)."
echo ""

if [[ ! -f "$CA_CERT" ]]; then
    echo "  ERROR: cognitum-ca.pem not found in $DIR"
    exit 1
fi

# Detect OS
if [[ "$(uname)" == "Darwin" ]]; then
    echo "  Detected: macOS"
    echo "  Installing to System Keychain (requires password)..."
    echo ""
    # Remove any existing Cognitum Device Local CA certs to prevent duplicates
    # macOS security tool fails to re-apply trust settings when multiple certs
    # with the same CN exist in the keychain.
    while sudo security find-certificate -Z -c "Cognitum Device Local CA" /Library/Keychains/System.keychain 2>/dev/null | grep -q "SHA-1 hash"; do
        OLD_SHA1=$(sudo security find-certificate -Z -c "Cognitum Device Local CA" /Library/Keychains/System.keychain 2>/dev/null | awk '/SHA-1 hash:/ {print $3; exit}')
        [ -z "$OLD_SHA1" ] && break
        sudo security delete-certificate -Z "$OLD_SHA1" /Library/Keychains/System.keychain 2>/dev/null || break
    done

    sudo security add-trusted-cert -d -r trustRoot -p ssl -p basic \
        -k /Library/Keychains/System.keychain "$CA_CERT"
    echo ""
    echo "  [OK] Cognitum CA installed to macOS System Keychain."
    echo ""
    echo "  NOTE: If you use Firefox, also import in:"
    echo "    Firefox → Settings → Privacy & Security → Certificates → View → Import"
    echo "    Or set security.enterprise_roots.enabled = true in about:config"
else
    echo "  Detected: Linux"
    echo "  Installing to system CA store (requires sudo)..."
    echo ""
    sudo cp "$CA_CERT" /usr/local/share/ca-certificates/cognitum-ca.crt
    sudo update-ca-certificates
    echo ""
    echo "  [OK] Cognitum CA installed to system certificate store."
fi

echo ""
echo "  You can now access your Cognitum Seed at:"
echo "    https://169.254.42.1:8443"
echo "    https://cognitum.local:8443"
echo ""
echo "  No more browser warnings!"
echo ""
