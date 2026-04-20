import reflex as rx
from typing import TypedDict, Optional
from datetime import datetime, timezone
import uuid


class GameData(TypedDict):
    id: str
    name: str
    description: str
    image_url: str
    creator_id: str
    creator_name: str
    created_at: str


class GameState(rx.State):
    games: list[GameData] = [
        {
            "id": "game-1",
            "name": "Space Explorer",
            "description": "A vast open-world space exploration game.",
            "image_url": "/placeholder.svg",
            "creator_id": "user-admin-1",
            "creator_name": "admin",
            "created_at": datetime.now(timezone.utc).isoformat(),
        },
        {
            "id": "game-2",
            "name": "Dragon's Quest",
            "description": "Epic fantasy RPG with dragons and magic.",
            "image_url": "/placeholder.svg",
            "creator_id": "user-mod-1",
            "creator_name": "moderator",
            "created_at": datetime.now(timezone.utc).isoformat(),
        },
        {
            "id": "game-3",
            "name": "Cyber Runner",
            "description": "Fast-paced cyberpunk parkour game.",
            "image_url": "/placeholder.svg",
            "creator_id": "user-admin-1",
            "creator_name": "admin",
            "created_at": datetime.now(timezone.utc).isoformat(),
        },
    ]
    current_game_id: str = ""
    show_add_game_modal: bool = False
    game_search_query: str = ""

    @rx.event
    def toggle_add_game_modal(self):
        self.show_add_game_modal = not self.show_add_game_modal

    @rx.event
    async def add_game(self, form_data: dict):
        from app.states.auth_state import AuthState

        auth = await self.get_state(AuthState)
        if not auth.is_logged_in:
            return rx.toast.error("You must be logged in to add a game.")
        name = form_data.get("name", "").strip()
        description = form_data.get("description", "").strip()
        if not name:
            return rx.toast.error("Game name is required.")
        new_game: GameData = {
            "id": str(uuid.uuid4()),
            "name": name,
            "description": description,
            "image_url": "/placeholder.svg",
            "creator_id": auth.current_user["id"],
            "creator_name": auth.current_user["username"],
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        self.games.append(new_game)
        self.show_add_game_modal = False
        return rx.toast.success("Game added successfully!")

    @rx.event
    def load_game_page(self):
        self.current_game_id = self.router.page.params.get("game_id", "")

    @rx.var
    def current_game(self) -> Optional[GameData]:
        for g in self.games:
            if g["id"] == self.current_game_id:
                return g
        return None

    @rx.var
    def filtered_games(self) -> list[GameData]:
        if not self.game_search_query:
            return self.games
        query = self.game_search_query.lower()
        return [
            g
            for g in self.games
            if query in g["name"].lower() or query in g["description"].lower()
        ]

    @rx.var
    def game_not_found(self) -> bool:
        return self.current_game_id != "" and self.current_game is None

    @rx.var
    async def game_stats(self) -> dict[str, dict[str, int]]:
        from app.states.bug_state import BugState

        bug_state = await self.get_state(BugState)
        stats = {}
        for g in self.games:
            gid = g["id"]
            game_bugs = [
                b
                for b in bug_state.bugs
                if b.get("game_id") == gid and (not b["is_archived"])
            ]
            critical = len([b for b in game_bugs if b["severity"] == "critical"])
            stats[gid] = {"total_bugs": len(game_bugs), "critical_bugs": critical}
        return stats