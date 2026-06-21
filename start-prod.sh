#!/bin/bash
set -e

# Start the Telegram bot in the background
python bot/main.py &
BOT_PID=$!

# Trap signals so we kill the bot when the container exits
trap "kill $BOT_PID 2>/dev/null; exit" SIGTERM SIGINT

# Start the API server in the foreground (keeps the container alive)
node --enable-source-maps artifacts/api-server/dist/index.mjs

# If the API server exits, clean up the bot too
kill $BOT_PID 2>/dev/null
