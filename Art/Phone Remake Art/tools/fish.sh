#!/bin/sh
# fish.sh <src.webp> <dst.webp>: at most 384 px wide
w=$(/opt/homebrew/bin/webpinfo "$1" 2>/dev/null | grep -m1 'Width' | awk '{print $2}')
if [ "${w:-999}" -gt 384 ]; then /opt/homebrew/bin/cwebp -quiet -q 78 -alpha_q 70 -m 4 -resize 384 0 "$1" -o "$2"; else /opt/homebrew/bin/cwebp -quiet -q 78 -alpha_q 70 -m 4 "$1" -o "$2"; fi
