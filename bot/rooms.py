import uuid
import time
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Room:
    room_id: str
    owner_id: int
    owner_name: str
    video_url: str
    video_title: str
    created_at: float = field(default_factory=time.time)
    is_playing: bool = False
    position_seconds: float = 0.0
    last_update: float = field(default_factory=time.time)
    members: dict = field(default_factory=dict)

    def add_member(self, user_id: int, user_name: str):
        self.members[user_id] = {
            "name": user_name,
            "joined_at": time.time(),
        }

    def remove_member(self, user_id: int):
        self.members.pop(user_id, None)

    def current_position(self) -> float:
        if self.is_playing:
            elapsed = time.time() - self.last_update
            return self.position_seconds + elapsed
        return self.position_seconds

    def play(self, position: Optional[float] = None):
        if position is not None:
            self.position_seconds = position
        else:
            self.position_seconds = self.current_position()
        self.is_playing = True
        self.last_update = time.time()

    def pause(self):
        self.position_seconds = self.current_position()
        self.is_playing = False
        self.last_update = time.time()

    def seek(self, position: float):
        self.position_seconds = position
        self.last_update = time.time()

    def member_count(self) -> int:
        return len(self.members)

    def member_list(self) -> list:
        return [info["name"] for info in self.members.values()]

    def status_text(self) -> str:
        pos = self.current_position()
        mins, secs = divmod(int(pos), 60)
        hrs, mins = divmod(mins, 60)
        if hrs:
            time_str = f"{hrs}:{mins:02d}:{secs:02d}"
        else:
            time_str = f"{mins}:{secs:02d}"
        state = "▶ Playing" if self.is_playing else "⏸ Paused"
        return f"{state} at {time_str}"


class RoomManager:
    def __init__(self):
        self._rooms: dict[str, Room] = {}
        self._user_rooms: dict[int, str] = {}

    def create_room(self, owner_id: int, owner_name: str, video_url: str, video_title: str) -> Room:
        room_id = str(uuid.uuid4())[:8].upper()
        room = Room(
            room_id=room_id,
            owner_id=owner_id,
            owner_name=owner_name,
            video_url=video_url,
            video_title=video_title,
        )
        room.add_member(owner_id, owner_name)
        self._rooms[room_id] = room
        self._user_rooms[owner_id] = room_id
        return room

    def get_room(self, room_id: str) -> Optional[Room]:
        return self._rooms.get(room_id.upper())

    def get_user_room(self, user_id: int) -> Optional[Room]:
        room_id = self._user_rooms.get(user_id)
        if room_id:
            return self._rooms.get(room_id)
        return None

    def join_room(self, room_id: str, user_id: int, user_name: str) -> Optional[Room]:
        room = self.get_room(room_id)
        if not room:
            return None
        old_room = self.get_user_room(user_id)
        if old_room and old_room.room_id != room.room_id:
            old_room.remove_member(user_id)
        room.add_member(user_id, user_name)
        self._user_rooms[user_id] = room.room_id
        return room

    def leave_room(self, user_id: int) -> Optional[Room]:
        room = self.get_user_room(user_id)
        if not room:
            return None
        room.remove_member(user_id)
        del self._user_rooms[user_id]
        if room.member_count() == 0:
            del self._rooms[room.room_id]
            return None
        if room.owner_id == user_id and room.member_count() > 0:
            new_owner_id = next(iter(room.members))
            room.owner_id = new_owner_id
            room.owner_name = room.members[new_owner_id]["name"]
        return room

    def delete_room(self, room_id: str):
        room = self._rooms.pop(room_id, None)
        if room:
            for uid in list(room.members.keys()):
                self._user_rooms.pop(uid, None)

    def all_rooms(self) -> list:
        return list(self._rooms.values())
