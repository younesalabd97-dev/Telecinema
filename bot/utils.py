import re
from urllib.parse import urlparse, parse_qs


YOUTUBE_REGEX = re.compile(
    r"(https?://)?(www\.)?"
    r"(youtube\.com/watch\?v=|youtu\.be/|youtube\.com/shorts/)"
    r"([a-zA-Z0-9_-]{11})"
)


def extract_youtube_id(url: str) -> str | None:
    match = YOUTUBE_REGEX.search(url)
    if match:
        return match.group(4)
    parsed = urlparse(url)
    if "youtube.com" in parsed.netloc:
        qs = parse_qs(parsed.query)
        vid = qs.get("v")
        if vid:
            return vid[0]
    return None


def youtube_watch_url(video_id: str) -> str:
    return f"https://www.youtube.com/watch?v={video_id}"


def format_room_info(room) -> str:
    members = ", ".join(room.member_list()) or "None"
    pos = room.current_position()
    mins, secs = divmod(int(pos), 60)
    hrs, mins = divmod(mins, 60)
    if hrs:
        time_str = f"{hrs}:{mins:02d}:{secs:02d}"
    else:
        time_str = f"{mins}:{secs:02d}"

    owner_label = f"👑 {room.owner_name}"
    state = "▶ Playing" if room.is_playing else "⏸ Paused"

    lines = [
        f"🎬 *Watch Room* `{room.room_id}`",
        f"",
        f"📺 Video: {room.video_url}",
        f"👑 Owner: {room.owner_name}",
        f"👥 Members ({room.member_count()}): {members}",
        f"",
        f"*Status:* {state} at {time_str}",
    ]
    return "\n".join(lines)


def parse_time(text: str) -> float | None:
    """Parse MM:SS or HH:MM:SS or bare seconds into float seconds."""
    text = text.strip()
    parts = text.split(":")
    try:
        if len(parts) == 1:
            return float(parts[0])
        elif len(parts) == 2:
            return int(parts[0]) * 60 + float(parts[1])
        elif len(parts) == 3:
            return int(parts[0]) * 3600 + int(parts[1]) * 60 + float(parts[2])
    except ValueError:
        return None
    return None
