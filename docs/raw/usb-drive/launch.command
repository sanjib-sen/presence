#!/bin/bash
# Cognitum Seed — Open guide
DIR="$(cd "$(dirname "$0")" && pwd)"
open "${DIR}/guide.html" 2>/dev/null || \
    echo "Open guide.html in your browser"
