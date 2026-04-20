import reflex as rx
from typing import TypedDict, Optional
from datetime import datetime, timezone
import uuid


class DiscussionPost(TypedDict):
    id: str
    bug_id: str
    author_name: str
    author_id: str
    content: str
    created_at: str
    parent_id: Optional[str]


class DiscussionState(rx.State):
    discussions: dict[str, list[DiscussionPost]] = {}
    current_bug_id: str = ""
    current_game_id: str = ""
    editing_post_id: str = ""
    edit_post_content: str = ""

    @rx.event
    def load_discussion(self):
        self.current_bug_id = self.router.page.params.get("bug_id", "")
        self.current_game_id = self.router.page.params.get("game_id", "")

    @rx.event
    def start_edit_post(self, post_id: str, content: str):
        self.editing_post_id = post_id
        self.edit_post_content = content

    @rx.event
    def cancel_edit_post(self):
        self.editing_post_id = ""

    @rx.event
    def save_post_edit(self):
        posts = self.discussions.get(self.current_bug_id, [])
        for p in posts:
            if p["id"] == self.editing_post_id:
                p["content"] = self.edit_post_content
                break
        self.editing_post_id = ""
        return rx.toast.success("Post updated!")

    @rx.var
    def current_posts(self) -> list[DiscussionPost]:
        return self.discussions.get(self.current_bug_id, [])

    @rx.var
    def post_count(self) -> int:
        return len(self.current_posts)

    @rx.event
    async def post_reply(self, form_data: dict):
        from app.states.auth_state import AuthState

        auth = await self.get_state(AuthState)
        if not auth.is_logged_in:
            return rx.toast.error("You must be logged in to post.")
        content = form_data.get("content", "").strip()
        if not content:
            return rx.toast.error("Post cannot be empty.")
        post: DiscussionPost = {
            "id": str(uuid.uuid4()),
            "bug_id": self.current_bug_id,
            "author_name": auth.current_user["username"],
            "author_id": auth.current_user["id"],
            "content": content,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "parent_id": None,
        }
        if self.current_bug_id not in self.discussions:
            self.discussions[self.current_bug_id] = []
        self.discussions[self.current_bug_id].append(post)
        return rx.toast.success("Reply posted.")

    @rx.event
    async def delete_post(self, post_id: str):
        from app.states.auth_state import AuthState

        auth = await self.get_state(AuthState)
        if not auth.is_logged_in:
            return
        posts = self.discussions.get(self.current_bug_id, [])
        for p in posts:
            if p["id"] == post_id:
                if auth.is_moderator or p["author_id"] == auth.current_user_id:
                    self.discussions[self.current_bug_id] = [
                        x for x in posts if x["id"] != post_id
                    ]
                    return rx.toast.success("Post deleted.")
        return rx.toast.error("Not authorized to delete this post.")