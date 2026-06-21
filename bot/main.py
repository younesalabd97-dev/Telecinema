import logging
import os
from telegram.ext import ApplicationBuilder, CommandHandler

from handlers import (
    cmd_start,
    cmd_help,
    cmd_create_room,
    cmd_join_room,
    cmd_leave_room,
    cmd_room,
    cmd_play,
    cmd_pause,
    cmd_seek,
    cmd_change_video,
    cmd_chat,
    cmd_kick,
    cmd_close_room,
)

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s — %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


def main():
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN environment variable is not set.")

    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("help", cmd_help))
    app.add_handler(CommandHandler("create_room", cmd_create_room))
    app.add_handler(CommandHandler("join_room", cmd_join_room))
    app.add_handler(CommandHandler("leave_room", cmd_leave_room))
    app.add_handler(CommandHandler("room", cmd_room))
    app.add_handler(CommandHandler("play", cmd_play))
    app.add_handler(CommandHandler("pause", cmd_pause))
    app.add_handler(CommandHandler("seek", cmd_seek))
    app.add_handler(CommandHandler("change_video", cmd_change_video))
    app.add_handler(CommandHandler("chat", cmd_chat))
    app.add_handler(CommandHandler("kick", cmd_kick))
    app.add_handler(CommandHandler("close_room", cmd_close_room))

    logger.info("Bot is starting...")
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
