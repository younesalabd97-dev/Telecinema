import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ContextTypes
from telegram.constants import ParseMode


def _get_webapp_url() -> str:
    url = os.environ.get("WEBAPP_URL", "").strip()
    if url:
        return url
    domains = os.environ.get("REPLIT_DOMAINS", "").strip()
    if domains:
        return f"https://{domains.split(',')[0].strip()}"
    return ""

from rooms import RoomManager
from utils import extract_youtube_id, youtube_watch_url, format_room_info, parse_time

logger = logging.getLogger(__name__)
room_manager = RoomManager()


def _user_display(user) -> str:
    return user.full_name or user.username or str(user.id)


async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👋 *Welcome to TeleCinema!*\n\n"
        "Watch YouTube videos in sync with your friends — right inside Telegram.\n\n"
        "🎬 *Commands:*\n"
        "/create\\_room `<YouTube URL>` — Create a new watch room\n"
        "/join\\_room `<ROOM ID>` — Join an existing room\n"
        "/leave\\_room — Leave your current room\n"
        "/room — Show your current room info\n"
        "/chat `<message>` — Send a message to your room\n"
        "/help — Show this help message\n\n"
        "🎮 *Room owner controls:*\n"
        "/play — Resume playback\n"
        "/pause — Pause playback\n"
        "/seek `<MM:SS>` — Jump to a time\n"
        "/change\\_video `<YouTube URL>` — Change the video\n"
        "/kick `<@username or user_id>` — Kick a member\n"
        "/close\\_room — Close and delete the room"
    )

    webapp_url = _get_webapp_url()
    if webapp_url:
        keyboard = [[InlineKeyboardButton("🎬 Open TeleCinema", web_app=WebAppInfo(url=webapp_url))]]
        reply_markup = InlineKeyboardMarkup(keyboard)
    else:
        reply_markup = None

    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN, reply_markup=reply_markup)


async def cmd_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await cmd_start(update, context)


async def cmd_create_room(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_name = _user_display(user)

    if not context.args:
        await update.message.reply_text(
            "❌ Please provide a YouTube URL.\n\nUsage: `/create_room <YouTube URL>`",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    url = context.args[0]
    video_id = extract_youtube_id(url)
    if not video_id:
        await update.message.reply_text(
            "❌ That doesn't look like a valid YouTube URL. Please try again."
        )
        return

    existing = room_manager.get_user_room(user.id)
    if existing:
        await update.message.reply_text(
            f"⚠️ You are already in room `{existing.room_id}`. "
            f"Use /leave\\_room first.",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    watch_url = youtube_watch_url(video_id)
    room = room_manager.create_room(user.id, user_name, watch_url, video_id)

    text = (
        f"✅ *Room created!*\n\n"
        f"🔑 Room ID: `{room.room_id}`\n"
        f"📺 Video: {watch_url}\n\n"
        f"Share this ID with friends so they can join with:\n"
        f"`/join_room {room.room_id}`\n\n"
        f"Use /play when everyone has joined!"
    )
    await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN)


async def cmd_join_room(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_name = _user_display(user)

    if not context.args:
        await update.message.reply_text(
            "❌ Please provide a room ID.\n\nUsage: `/join_room <ROOM ID>`",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    room_id = context.args[0].upper()
    existing = room_manager.get_user_room(user.id)
    if existing and existing.room_id == room_id:
        await update.message.reply_text("ℹ️ You are already in this room.")
        return

    room = room_manager.join_room(room_id, user.id, user_name)
    if not room:
        await update.message.reply_text(
            f"❌ Room `{room_id}` not found. Check the ID and try again.",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    join_msg = format_room_info(room)
    await update.message.reply_text(
        f"✅ You joined room `{room.room_id}`!\n\n{join_msg}",
        parse_mode=ParseMode.MARKDOWN,
    )

    await _broadcast(
        context,
        room,
        f"👤 *{user_name}* joined the room!",
        exclude=user.id,
    )


async def cmd_leave_room(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_name = _user_display(user)

    room_before = room_manager.get_user_room(user.id)
    if not room_before:
        await update.message.reply_text("ℹ️ You are not in any room.")
        return

    room_id = room_before.room_id
    remaining = room_manager.leave_room(user.id)

    await update.message.reply_text(f"👋 You left room `{room_id}`.", parse_mode=ParseMode.MARKDOWN)

    if remaining:
        msg = f"👤 *{user_name}* left the room."
        if remaining.owner_id != room_before.owner_id:
            msg += f"\n👑 *{remaining.owner_name}* is now the room owner."
        await _broadcast(context, remaining, msg)


async def cmd_room(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    room = room_manager.get_user_room(user.id)
    if not room:
        await update.message.reply_text(
            "ℹ️ You are not in any room. Use /create\\_room or /join\\_room.",
            parse_mode=ParseMode.MARKDOWN,
        )
        return
    await update.message.reply_text(format_room_info(room), parse_mode=ParseMode.MARKDOWN)


async def cmd_play(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    room = room_manager.get_user_room(user.id)
    if not room:
        await update.message.reply_text("ℹ️ You are not in any room.")
        return
    if room.owner_id != user.id:
        await update.message.reply_text("❌ Only the room owner can control playback.")
        return
    if room.is_playing:
        await update.message.reply_text("▶️ Already playing.")
        return

    room.play()
    pos = room.position_seconds
    mins, secs = divmod(int(pos), 60)
    await _broadcast(
        context,
        room,
        f"▶️ *Playback resumed* at {mins}:{secs:02d}\n\n📺 {room.video_url}",
    )


async def cmd_pause(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    room = room_manager.get_user_room(user.id)
    if not room:
        await update.message.reply_text("ℹ️ You are not in any room.")
        return
    if room.owner_id != user.id:
        await update.message.reply_text("❌ Only the room owner can control playback.")
        return
    if not room.is_playing:
        await update.message.reply_text("⏸ Already paused.")
        return

    room.pause()
    pos = room.position_seconds
    mins, secs = divmod(int(pos), 60)
    await _broadcast(
        context,
        room,
        f"⏸ *Playback paused* at {mins}:{secs:02d}",
    )


async def cmd_seek(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    room = room_manager.get_user_room(user.id)
    if not room:
        await update.message.reply_text("ℹ️ You are not in any room.")
        return
    if room.owner_id != user.id:
        await update.message.reply_text("❌ Only the room owner can control playback.")
        return
    if not context.args:
        await update.message.reply_text(
            "❌ Usage: `/seek MM:SS` or `/seek <seconds>`",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    position = parse_time(context.args[0])
    if position is None or position < 0:
        await update.message.reply_text("❌ Invalid time. Use `MM:SS` or bare seconds.", parse_mode=ParseMode.MARKDOWN)
        return

    room.seek(position)
    mins, secs = divmod(int(position), 60)
    hrs, mins = divmod(mins, 60)
    time_str = f"{hrs}:{mins:02d}:{secs:02d}" if hrs else f"{mins}:{secs:02d}"

    await _broadcast(
        context,
        room,
        f"⏩ *Seeking to {time_str}*\n\n📺 {room.video_url}&t={int(position)}s",
    )


async def cmd_change_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    room = room_manager.get_user_room(user.id)
    if not room:
        await update.message.reply_text("ℹ️ You are not in any room.")
        return
    if room.owner_id != user.id:
        await update.message.reply_text("❌ Only the room owner can change the video.")
        return
    if not context.args:
        await update.message.reply_text(
            "❌ Usage: `/change_video <YouTube URL>`",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    url = context.args[0]
    video_id = extract_youtube_id(url)
    if not video_id:
        await update.message.reply_text("❌ Invalid YouTube URL.")
        return

    watch_url = youtube_watch_url(video_id)
    room.video_url = watch_url
    room.video_title = video_id
    room.pause()
    room.seek(0)

    await _broadcast(
        context,
        room,
        f"🔄 *Video changed!*\n\n📺 {watch_url}\n\nReady to watch — owner will start playback.",
    )


async def cmd_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    user_name = _user_display(user)
    room = room_manager.get_user_room(user.id)
    if not room:
        await update.message.reply_text("ℹ️ You are not in any room.")
        return
    if not context.args:
        await update.message.reply_text("❌ Usage: `/chat <message>`", parse_mode=ParseMode.MARKDOWN)
        return

    message = " ".join(context.args)
    status = room.status_text()
    await _broadcast(
        context,
        room,
        f"💬 *{user_name}:* {message}\n\n_{status}_",
        exclude=user.id,
    )
    await update.message.reply_text(f"✅ Message sent to room `{room.room_id}`.", parse_mode=ParseMode.MARKDOWN)


async def cmd_kick(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    room = room_manager.get_user_room(user.id)
    if not room:
        await update.message.reply_text("ℹ️ You are not in any room.")
        return
    if room.owner_id != user.id:
        await update.message.reply_text("❌ Only the room owner can kick members.")
        return
    if not context.args:
        await update.message.reply_text(
            "❌ Usage: `/kick <user_id>`\n\nYou can see user IDs in /room",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    try:
        target_id = int(context.args[0])
    except ValueError:
        await update.message.reply_text("❌ Please provide a numeric user ID.")
        return

    if target_id == user.id:
        await update.message.reply_text("❌ You cannot kick yourself.")
        return
    if target_id not in room.members:
        await update.message.reply_text("❌ That user is not in this room.")
        return

    target_name = room.members[target_id]["name"]
    room.remove_member(target_id)
    from rooms import room_manager as rm
    rm._user_rooms.pop(target_id, None)

    try:
        await context.bot.send_message(
            target_id,
            f"❌ You were kicked from room `{room.room_id}`.",
            parse_mode=ParseMode.MARKDOWN,
        )
    except Exception:
        pass

    await _broadcast(context, room, f"🚫 *{target_name}* was kicked from the room.")
    await update.message.reply_text(f"✅ Kicked {target_name}.")


async def cmd_close_room(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    room = room_manager.get_user_room(user.id)
    if not room:
        await update.message.reply_text("ℹ️ You are not in any room.")
        return
    if room.owner_id != user.id:
        await update.message.reply_text("❌ Only the room owner can close the room.")
        return

    members_copy = list(room.members.keys())
    room_id = room.room_id
    room_manager.delete_room(room_id)

    for member_id in members_copy:
        try:
            await context.bot.send_message(
                member_id,
                f"🔴 Room `{room_id}` was closed by the owner.",
                parse_mode=ParseMode.MARKDOWN,
            )
        except Exception:
            pass


async def _broadcast(context: ContextTypes.DEFAULT_TYPE, room, text: str, exclude: int | None = None):
    for member_id in list(room.members.keys()):
        if exclude and member_id == exclude:
            continue
        try:
            await context.bot.send_message(member_id, text, parse_mode=ParseMode.MARKDOWN)
        except Exception as e:
            logger.warning(f"Could not send to {member_id}: {e}")
