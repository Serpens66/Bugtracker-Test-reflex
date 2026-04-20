import reflex as rx
from typing import TypedDict, Optional
import hashlib
from datetime import datetime, timezone
import uuid


class UserData(TypedDict):
    id: str
    username: str
    password_hash: str
    role: str
    is_banned: bool
    created_at: str


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


class AuthState(rx.State):
    current_user: Optional[UserData] = None
    users: list[UserData] = [
        {
            "id": "user-admin-1",
            "username": "admin",
            "password_hash": hash_password("admin123"),
            "role": "admin",
            "is_banned": False,
            "created_at": datetime.now(timezone.utc).isoformat(),
        },
        {
            "id": "user-mod-1",
            "username": "moderator",
            "password_hash": hash_password("mod123"),
            "role": "moderator",
            "is_banned": False,
            "created_at": datetime.now(timezone.utc).isoformat(),
        },
        {
            "id": "user-reg-1",
            "username": "testuser",
            "password_hash": hash_password("user123"),
            "role": "user",
            "is_banned": False,
            "created_at": datetime.now(timezone.utc).isoformat(),
        },
    ]
    show_login_modal: bool = False
    show_register_modal: bool = False
    login_error: str = ""
    register_error: str = ""

    @rx.var
    def is_logged_in(self) -> bool:
        return self.current_user is not None

    @rx.var
    def is_admin(self) -> bool:
        return self.current_user is not None and self.current_user["role"] == "admin"

    @rx.var
    def is_moderator(self) -> bool:
        return self.current_user is not None and self.current_user["role"] in [
            "admin",
            "moderator",
        ]

    @rx.var
    def is_banned(self) -> bool:
        return self.current_user is not None and self.current_user["is_banned"]

    @rx.var
    def current_username(self) -> str:
        return self.current_user["username"] if self.current_user else ""

    @rx.var
    def current_user_role(self) -> str:
        return self.current_user["role"] if self.current_user else ""

    @rx.var
    def current_user_id(self) -> str:
        return self.current_user["id"] if self.current_user else ""

    @rx.event
    def toggle_login_modal(self):
        self.show_login_modal = not self.show_login_modal
        self.login_error = ""
        self.show_register_modal = False

    @rx.event
    def toggle_register_modal(self):
        self.show_register_modal = not self.show_register_modal
        self.register_error = ""
        self.show_login_modal = False

    @rx.event
    def login(self, form_data: dict):
        username = form_data.get("username", "").strip()
        password = form_data.get("password", "")
        if not username or not password:
            self.login_error = "Username and password are required."
            return
        hashed = hash_password(password)
        for user in self.users:
            if user["username"] == username and user["password_hash"] == hashed:
                if user["is_banned"]:
                    self.login_error = "This account is banned."
                    return
                self.current_user = user
                self.show_login_modal = False
                self.login_error = ""
                return rx.toast.success(f"Welcome back, {username}!")
        self.login_error = "Invalid username or password."

    @rx.event
    def register(self, form_data: dict):
        username = form_data.get("username", "").strip()
        password = form_data.get("password", "")
        confirm = form_data.get("confirm_password", "")
        if not username or not password:
            self.register_error = "Username and password are required."
            return
        if password != confirm:
            self.register_error = "Passwords do not match."
            return
        for user in self.users:
            if user["username"] == username:
                self.register_error = "Username already exists."
                return
        new_user: UserData = {
            "id": str(uuid.uuid4()),
            "username": username,
            "password_hash": hash_password(password),
            "role": "user",
            "is_banned": False,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        self.users.append(new_user)
        self.current_user = new_user
        self.show_register_modal = False
        self.register_error = ""
        return rx.toast.success("Registration successful!")

    @rx.event
    def logout(self):
        self.current_user = None
        return rx.redirect("/")

    @rx.event
    def promote_user(self, user_id: str):
        if not self.is_admin:
            return
        for i, user in enumerate(self.users):
            if user["id"] == user_id and user["role"] == "user":
                self.users[i]["role"] = "moderator"
                return rx.toast.success(f"Promoted {user['username']} to moderator.")

    @rx.event
    def demote_user(self, user_id: str):
        if not self.is_admin:
            return
        for i, user in enumerate(self.users):
            if user["id"] == user_id and user["role"] == "moderator":
                self.users[i]["role"] = "user"
                return rx.toast.success(f"Demoted {user['username']} to user.")

    @rx.event
    def toggle_ban_user(self, user_id: str):
        if not self.is_moderator:
            return
        for i, user in enumerate(self.users):
            if user["id"] == user_id:
                if self.current_user["role"] == "moderator" and user["role"] in [
                    "admin",
                    "moderator",
                ]:
                    return rx.toast.error("You cannot ban this user.")
                if self.current_user["id"] == user_id:
                    return rx.toast.error("You cannot ban yourself.")
                self.users[i]["is_banned"] = not self.users[i]["is_banned"]
                status = "banned" if self.users[i]["is_banned"] else "unbanned"
                return rx.toast.success(f"User {user['username']} has been {status}.")