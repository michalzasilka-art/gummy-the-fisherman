#!/bin/bash
# Starts a small local web server for the game and opens it in your browser. Close this window to stop it.
cd "$(dirname "$0")" || exit 1
( sleep 1.5; open "http://localhost:8091/gummy-fisherman-copy/" ) &
echo "Playing Gummy the Fisherman at http://localhost:8091/gummy-fisherman-copy/  (close this window to stop)"
exec python3 -m http.server 8091 --bind 127.0.0.1
