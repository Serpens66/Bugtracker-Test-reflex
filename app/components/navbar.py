import reflex as rx
from app.states.bug_state import BugState
from app.states.auth_state import AuthState
from app.states.game_state import GameState


def navbar() -> rx.Component:
    return rx.el.nav(
        rx.el.div(
            rx.el.div(
                rx.el.a(
                    rx.el.div(
                        rx.icon("bug", class_name="h-6 w-6 text-indigo-600"),
                        rx.el.span(
                            "BugTracker",
                            class_name="text-xl font-bold tracking-tight text-gray-900",
                        ),
                        class_name="flex items-center gap-2",
                    ),
                    href="/",
                ),
                rx.el.div(
                    rx.el.a(
                        "Games",
                        href="/",
                        class_name=rx.cond(
                            BugState.router.page.full_path == "/",
                            "text-sm font-bold text-indigo-600",
                            "text-sm font-medium text-gray-600 hover:text-indigo-600 transition-colors",
                        ),
                    ),
                    rx.cond(
                        BugState.current_game_id != "",
                        rx.el.a(
                            rx.cond(
                                GameState.current_game,
                                GameState.current_game["name"],
                                "Game Bugs",
                            ),
                            href=f"/game/{BugState.current_game_id}",
                            class_name="text-sm font-bold text-indigo-600",
                        ),
                    ),
                    rx.el.a(
                        "Dashboard",
                        href="/dashboard",
                        class_name=rx.cond(
                            BugState.router.page.full_path == "/dashboard",
                            "text-sm font-bold text-indigo-600",
                            "text-sm font-medium text-gray-600 hover:text-indigo-600 transition-colors",
                        ),
                    ),
                    class_name="hidden md:flex items-center gap-8 ml-10",
                ),
                class_name="flex items-center",
            ),
            rx.el.div(
                rx.cond(
                    BugState.current_game_id != "",
                    rx.el.div(
                        rx.icon(
                            "search",
                            class_name="absolute left-3 top-1/2 -translate-y-1/2 h-4 w-4 text-gray-400",
                        ),
                        rx.el.input(
                            placeholder="Search bugs...",
                            on_change=BugState.set_search_query,
                            class_name="pl-10 pr-10 py-2 border border-gray-200 rounded-xl text-sm w-48 lg:w-64 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all",
                            default_value=BugState.search_query,
                        ),
                        rx.cond(
                            BugState.search_query != "",
                            rx.el.button(
                                rx.icon("x", class_name="h-4 w-4"),
                                on_click=BugState.set_search_query(""),
                                class_name="absolute right-3 top-1/2 -translate-y-1/2 text-gray-400 hover:text-indigo-600",
                            ),
                        ),
                        class_name="relative hidden sm:block",
                    ),
                ),
                rx.cond(
                    AuthState.is_admin,
                    rx.el.a(
                        "Admin",
                        href="/admin",
                        class_name="text-sm font-bold text-indigo-600 mr-2",
                    ),
                ),
                rx.cond(
                    AuthState.is_logged_in,
                    rx.el.div(
                        rx.el.span(
                            AuthState.current_username,
                            class_name="text-sm font-semibold text-gray-700 mr-2",
                        ),
                        rx.el.span(
                            AuthState.current_user_role,
                            class_name=rx.match(
                                AuthState.current_user_role,
                                (
                                    "admin",
                                    "px-2 py-1 rounded-full text-xs font-bold bg-red-100 text-red-700",
                                ),
                                (
                                    "moderator",
                                    "px-2 py-1 rounded-full text-xs font-bold bg-purple-100 text-purple-700",
                                ),
                                "px-2 py-1 rounded-full text-xs font-bold bg-gray-100 text-gray-700",
                            ),
                        ),
                        rx.cond(
                            BugState.current_game_id != "",
                            rx.el.button(
                                rx.icon("plus", class_name="h-4 w-4 mr-2"),
                                "Report Bug",
                                on_click=BugState.toggle_report_form,
                                class_name="ml-4 bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-lg text-sm font-semibold transition-all shadow-sm flex items-center active:scale-95",
                            ),
                        ),
                        rx.el.button(
                            "Logout",
                            on_click=AuthState.logout,
                            class_name="ml-2 px-4 py-2 text-sm font-semibold text-gray-600 hover:text-gray-900 transition-colors",
                        ),
                        class_name="flex items-center",
                    ),
                    rx.el.div(
                        rx.el.button(
                            "Login",
                            on_click=AuthState.toggle_login_modal,
                            class_name="px-4 py-2 text-sm font-semibold text-gray-600 hover:text-gray-900 transition-colors",
                        ),
                        rx.el.button(
                            "Register",
                            on_click=AuthState.toggle_register_modal,
                            class_name="ml-2 bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-lg text-sm font-semibold transition-all shadow-sm",
                        ),
                        class_name="flex items-center",
                    ),
                ),
                class_name="flex items-center gap-4",
            ),
            class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between",
        ),
        class_name="bg-white border-b border-gray-200 sticky top-0 z-40",
    )