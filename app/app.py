import reflex as rx
from app.states.bug_state import BugState, BugDetailState, SolutionData
from app.states.dashboard_state import DashboardState
from app.states.auth_state import AuthState
from app.states.discussion_state import DiscussionState
from app.states.game_state import GameState, GameData
from app.components.navbar import navbar
from app.components.bug_card import bug_card
from app.components.report_modal import report_modal
from app.components.badges import severity_badge, tag_pill_styled
from app.components.auth_modals import login_modal, register_modal
from app.components.bbcode_text import bbcode_help


def filter_section(
    title: str, items: list[tuple[str, str]], current_val: str, filter_key: str
) -> rx.Component:
    return rx.el.div(
        rx.el.h4(
            title,
            class_name="text-xs font-bold text-gray-400 uppercase tracking-widest mb-3",
        ),
        rx.el.div(
            rx.foreach(
                items,
                lambda x: rx.el.button(
                    x[0],
                    on_click=lambda: BugState.set_filter(filter_key, x[1]),
                    class_name=rx.cond(
                        current_val == x[1],
                        "w-full text-left px-3 py-2 rounded-lg text-sm font-semibold bg-indigo-50 text-indigo-700",
                        "w-full text-left px-3 py-2 rounded-lg text-sm font-medium text-gray-600 hover:bg-gray-50 hover:text-gray-900 transition-all",
                    ),
                ),
            ),
            class_name="space-y-1",
        ),
        class_name="mb-8",
    )


def game_bug_directory() -> rx.Component:
    return rx.el.div(
        navbar(),
        report_modal(),
        login_modal(),
        register_modal(),
        rx.el.main(
            rx.el.div(
                rx.el.aside(
                    rx.el.div(
                        rx.el.a(
                            rx.el.div(
                                rx.icon("arrow-left", class_name="h-4 w-4 mr-2"),
                                "Back to Games",
                                class_name="flex items-center text-sm font-semibold text-gray-500 hover:text-indigo-600 transition-colors mb-6",
                            ),
                            href="/",
                        ),
                        filter_section(
                            "Severity",
                            [
                                ("All Levels", "all"),
                                ("Critical", "critical"),
                                ("High", "high"),
                                ("Medium", "medium"),
                                ("Low", "low"),
                            ],
                            BugState.severity_filter,
                            "severity",
                        ),
                        filter_section(
                            "Platform",
                            [
                                ("All Platforms", "all"),
                                ("PC", "platform-pc"),
                                ("Console", "platform-console"),
                                ("Handheld", "platform-handheld"),
                            ],
                            BugState.platform_filter,
                            "platform",
                        ),
                        filter_section(
                            "Mode",
                            [
                                ("All Modes", "all"),
                                ("Singleplayer", "mode-sp"),
                                ("Multiplayer", "mode-mp"),
                            ],
                            BugState.mode_filter,
                            "mode",
                        ),
                        filter_section(
                            "Bug Type",
                            [
                                ("All Types", "all"),
                                ("Technical", "type-technical"),
                                ("UI", "type-ui"),
                                ("Gameplay", "type-gameplay"),
                            ],
                            BugState.bugtype_filter,
                            "bugtype",
                        ),
                        rx.el.div(
                            rx.el.h4(
                                "Filter by Tag",
                                class_name="text-xs font-bold text-gray-400 uppercase tracking-widest mb-3",
                            ),
                            rx.el.div(
                                rx.el.button(
                                    "All Tags",
                                    on_click=lambda: BugState.set_filter("tag", "all"),
                                    class_name=rx.cond(
                                        BugState.tag_filter == "all",
                                        "w-full text-left px-3 py-2 rounded-lg text-sm font-semibold bg-indigo-50 text-indigo-700",
                                        "w-full text-left px-3 py-2 rounded-lg text-sm font-medium text-gray-600 hover:bg-gray-50 transition-all",
                                    ),
                                ),
                                rx.foreach(
                                    BugState.tags,
                                    lambda t: rx.el.button(
                                        t["name"],
                                        on_click=lambda: BugState.set_filter(
                                            "tag", t["id"]
                                        ),
                                        class_name=rx.cond(
                                            BugState.tag_filter == t["id"],
                                            "w-full text-left px-3 py-2 rounded-lg text-sm font-semibold bg-indigo-50 text-indigo-700",
                                            "w-full text-left px-3 py-2 rounded-lg text-sm font-medium text-gray-600 hover:bg-gray-50 transition-all",
                                        ),
                                    ),
                                ),
                                class_name="space-y-1 mb-8",
                            ),
                        ),
                        filter_section(
                            "Sort By",
                            [
                                ("Newest First", "newest"),
                                ("Oldest First", "oldest"),
                                ("Most Critical", "most_critical"),
                            ],
                            BugState.sort_by,
                            "sort",
                        ),
                        class_name="sticky top-24",
                    ),
                    class_name="hidden lg:block w-64 flex-shrink-0",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.cond(
                                GameState.current_game,
                                rx.el.h2(
                                    f"{GameState.current_game['name']} Bugs",
                                    class_name="text-2xl font-bold text-gray-900",
                                ),
                                rx.el.h2(
                                    "Bug Directory",
                                    class_name="text-2xl font-bold text-gray-900",
                                ),
                            ),
                            rx.el.div(
                                rx.el.div(
                                    rx.cond(
                                        BugState.filtered_bugs.length() > 0,
                                        rx.el.p(
                                            f"Showing {BugState.filtered_bugs.length()} community reported issues",
                                            class_name="text-sm text-gray-500",
                                        ),
                                        rx.el.p(
                                            "No bugs found matching your criteria",
                                            class_name="text-sm text-gray-500",
                                        ),
                                    )
                                ),
                                rx.cond(
                                    BugState.search_query != "",
                                    rx.el.span(
                                        f'Results for "{BugState.search_query}"',
                                        class_name="text-xs font-bold text-indigo-500 bg-indigo-50 px-2 py-0.5 rounded ml-2",
                                    ),
                                ),
                                class_name="mt-1 flex items-center",
                            ),
                        ),
                        rx.el.button(
                            rx.icon("sliders-horizontal", class_name="h-4 w-4 mr-2"),
                            "Advanced Search",
                            on_click=BugState.toggle_advanced_search,
                            class_name="text-xs font-bold text-gray-500 hover:text-indigo-600 flex items-center transition-colors",
                        ),
                        class_name="mb-8 flex justify-between items-end",
                    ),
                    rx.cond(
                        BugState.show_advanced_search,
                        rx.el.div(
                            rx.el.div(
                                rx.el.p(
                                    "Match Mode",
                                    class_name="text-xs font-bold text-gray-500 uppercase mb-2",
                                ),
                                rx.el.div(
                                    rx.el.button(
                                        "Any word",
                                        on_click=lambda: BugState.set_search_match_mode(
                                            "any"
                                        ),
                                        class_name=rx.cond(
                                            BugState.search_match_mode == "any",
                                            "px-3 py-1.5 rounded-lg text-xs font-bold bg-indigo-600 text-white",
                                            "px-3 py-1.5 rounded-lg text-xs font-bold bg-gray-100 text-gray-600 hover:bg-gray-200 transition-all",
                                        ),
                                    ),
                                    rx.el.button(
                                        "All words",
                                        on_click=lambda: BugState.set_search_match_mode(
                                            "all"
                                        ),
                                        class_name=rx.cond(
                                            BugState.search_match_mode == "all",
                                            "px-3 py-1.5 rounded-lg text-xs font-bold bg-indigo-600 text-white",
                                            "px-3 py-1.5 rounded-lg text-xs font-bold bg-gray-100 text-gray-600 hover:bg-gray-200 transition-all",
                                        ),
                                    ),
                                    class_name="flex gap-2",
                                ),
                            ),
                            rx.el.div(
                                rx.el.p(
                                    "Search In",
                                    class_name="text-xs font-bold text-gray-500 uppercase mb-2",
                                ),
                                rx.el.div(
                                    rx.el.button(
                                        "Title only",
                                        on_click=lambda: BugState.set_search_scope(
                                            "title_only"
                                        ),
                                        class_name=rx.cond(
                                            BugState.search_scope == "title_only",
                                            "px-3 py-1.5 rounded-lg text-xs font-bold bg-indigo-600 text-white",
                                            "px-3 py-1.5 rounded-lg text-xs font-bold bg-gray-100 text-gray-600 hover:bg-gray-200 transition-all",
                                        ),
                                    ),
                                    rx.el.button(
                                        "Full bug report",
                                        on_click=lambda: BugState.set_search_scope(
                                            "full_bugreport"
                                        ),
                                        class_name=rx.cond(
                                            BugState.search_scope == "full_bugreport",
                                            "px-3 py-1.5 rounded-lg text-xs font-bold bg-indigo-600 text-white",
                                            "px-3 py-1.5 rounded-lg text-xs font-bold bg-gray-100 text-gray-600 hover:bg-gray-200 transition-all",
                                        ),
                                    ),
                                    rx.el.button(
                                        "+ Workarounds",
                                        on_click=lambda: BugState.set_search_scope(
                                            "include_workarounds"
                                        ),
                                        class_name=rx.cond(
                                            BugState.search_scope
                                            == "include_workarounds",
                                            "px-3 py-1.5 rounded-lg text-xs font-bold bg-indigo-600 text-white",
                                            "px-3 py-1.5 rounded-lg text-xs font-bold bg-gray-100 text-gray-600 hover:bg-gray-200 transition-all",
                                        ),
                                    ),
                                    rx.el.button(
                                        "+ Discussions",
                                        on_click=lambda: BugState.set_search_scope(
                                            "include_discussions"
                                        ),
                                        class_name=rx.cond(
                                            BugState.search_scope
                                            == "include_discussions",
                                            "px-3 py-1.5 rounded-lg text-xs font-bold bg-indigo-600 text-white",
                                            "px-3 py-1.5 rounded-lg text-xs font-bold bg-gray-100 text-gray-600 hover:bg-gray-200 transition-all",
                                        ),
                                    ),
                                    class_name="flex flex-wrap gap-2",
                                ),
                            ),
                            class_name="bg-white border border-gray-100 rounded-2xl p-6 mb-8 flex flex-col sm:flex-row gap-8 shadow-sm",
                        ),
                    ),
                    rx.cond(
                        BugState.filtered_bugs.length() > 0,
                        rx.el.div(
                            rx.foreach(BugState.filtered_bugs, bug_card),
                            class_name="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6",
                        ),
                        rx.el.div(
                            rx.icon(
                                "search-x", class_name="h-12 w-12 text-gray-300 mb-4"
                            ),
                            rx.el.h3(
                                "No matching bugs",
                                class_name="text-lg font-semibold text-gray-900",
                            ),
                            rx.el.p(
                                "Try adjusting your filters or search query to find what you're looking for.",
                                class_name="text-gray-500",
                            ),
                            rx.el.button(
                                "Clear All Filters",
                                on_click=[
                                    BugState.set_severity_filter("all"),
                                    BugState.set_platform_filter("all"),
                                    BugState.set_mode_filter("all"),
                                    BugState.set_bugtype_filter("all"),
                                    BugState.set_tag_filter("all"),
                                    BugState.set_search_query(""),
                                ],
                                class_name="mt-6 text-sm font-bold text-indigo-600 hover:text-indigo-700 bg-indigo-50 px-6 py-2 rounded-xl transition-all",
                            ),
                            class_name="bg-white border-2 border-dashed border-gray-200 rounded-3xl py-24 flex flex-col items-center text-center px-6",
                        ),
                    ),
                    class_name="flex-1",
                ),
                class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 flex gap-12",
            )
        ),
        rx.el.footer(
            rx.el.div(
                rx.el.div(
                    rx.icon("bug", class_name="h-4 w-4 text-gray-400"),
                    rx.el.span(
                        "Community Bug Tracker",
                        class_name="text-sm font-bold text-gray-500",
                    ),
                    class_name="flex items-center gap-2",
                ),
                rx.el.p(
                    "Built for communities to stay informed.",
                    class_name="text-xs text-gray-400",
                ),
                class_name="max-w-7xl mx-auto px-4 py-8 flex flex-col items-center gap-2 border-t border-gray-100",
            ),
            class_name="bg-white mt-12",
        ),
        class_name="min-h-screen bg-gray-50 font-['Inter']",
    )


def game_card(game: GameData) -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.el.h3(
                rx.el.span("🎮 "),
                game["name"],
                class_name="text-xl font-bold text-gray-900 mb-2",
            ),
            rx.el.p(
                game["description"],
                class_name="text-sm text-gray-600 line-clamp-2 mb-4 h-10",
            ),
            rx.el.div(
                rx.cond(
                    GameState.game_stats.contains(game["id"]),
                    rx.el.div(
                        rx.el.span(
                            f"{GameState.game_stats[game['id']]['total_bugs']} bugs · ",
                            class_name="font-semibold",
                        ),
                        rx.el.span(
                            f"{GameState.game_stats[game['id']]['critical_bugs']} critical",
                            class_name="text-red-600 font-semibold",
                        ),
                        class_name="text-xs text-gray-500 mb-3",
                    ),
                    rx.el.div(
                        "0 bugs", class_name="text-xs text-gray-500 mb-3 font-semibold"
                    ),
                )
            ),
            rx.el.div(
                rx.el.span(
                    f"Created by {game['creator_name']} · ",
                    class_name="text-[10px] text-gray-400",
                ),
                rx.moment(
                    game["created_at"],
                    from_now=True,
                    class_name="text-[10px] text-gray-400",
                ),
                class_name="mt-auto border-t border-gray-100 pt-3",
            ),
            class_name="bg-white p-6 rounded-2xl border border-gray-200 shadow-sm hover:shadow-md hover:border-indigo-300 transition-all flex flex-col h-full cursor-pointer group",
        ),
        href=f"/game/{game['id']}",
    )


def add_game_modal() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "Add New Game", class_name="text-2xl font-bold text-gray-900 mb-6"
                ),
                rx.el.form(
                    rx.el.div(
                        rx.el.label(
                            "Game Name",
                            class_name="block text-sm font-semibold text-gray-700 mb-1",
                        ),
                        rx.el.input(
                            name="name",
                            placeholder="Enter game name...",
                            class_name="w-full px-4 py-2 border border-gray-300 rounded-lg outline-none focus:ring-2 focus:ring-indigo-500",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Description",
                            class_name="block text-sm font-semibold text-gray-700 mb-1",
                        ),
                        rx.el.textarea(
                            name="description",
                            placeholder="Describe the game...",
                            rows="3",
                            class_name="w-full px-4 py-2 border border-gray-300 rounded-lg outline-none focus:ring-2 focus:ring-indigo-500 resize-none",
                        ),
                        class_name="mb-6",
                    ),
                    rx.el.div(
                        rx.el.button(
                            "Cancel",
                            type="button",
                            on_click=GameState.toggle_add_game_modal,
                            class_name="px-4 py-2 text-sm font-semibold text-gray-600",
                        ),
                        rx.el.button(
                            "Add Game",
                            type="submit",
                            class_name="px-6 py-2 text-sm font-semibold text-white bg-indigo-600 rounded-lg",
                        ),
                        class_name="flex justify-end gap-3",
                    ),
                    on_submit=GameState.add_game,
                    reset_on_submit=True,
                ),
                class_name="bg-white p-8 rounded-2xl shadow-2xl w-full max-w-md relative",
            ),
            class_name="fixed inset-0 z-50 flex items-center justify-center p-4 bg-gray-900/60 backdrop-blur-sm",
        ),
        class_name=rx.cond(GameState.show_add_game_modal, "block", "hidden"),
    )


def index() -> rx.Component:
    return rx.el.div(
        navbar(),
        login_modal(),
        register_modal(),
        add_game_modal(),
        rx.el.main(
            rx.el.div(
                rx.el.div(
                    rx.el.h1(
                        "Community Bug Tracker",
                        class_name="text-4xl md:text-5xl font-black text-gray-900 mb-4",
                    ),
                    rx.el.p(
                        "Track and report bugs across your favorite games.",
                        class_name="text-xl text-gray-500 mb-10",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.icon(
                                "search",
                                class_name="absolute left-4 top-1/2 -translate-y-1/2 h-5 w-5 text-gray-400",
                            ),
                            rx.el.input(
                                placeholder="Search games...",
                                on_change=GameState.set_game_search_query,
                                class_name="pl-12 pr-4 py-4 w-full md:w-96 rounded-2xl border-2 border-gray-100 focus:border-indigo-500 focus:ring-0 outline-none text-gray-700 shadow-sm transition-all",
                            ),
                            class_name="relative w-full md:w-auto",
                        ),
                        rx.cond(
                            AuthState.is_logged_in,
                            rx.el.button(
                                rx.icon("plus", class_name="h-5 w-5 mr-2"),
                                "Add Game",
                                on_click=GameState.toggle_add_game_modal,
                                class_name="bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-4 px-6 rounded-2xl flex items-center transition-all shadow-sm whitespace-nowrap",
                            ),
                        ),
                        class_name="flex flex-col md:flex-row items-center gap-4 justify-center",
                    ),
                    class_name="text-center py-20 bg-white border-b border-gray-100",
                ),
                rx.el.div(
                    rx.cond(
                        GameState.filtered_games.length() > 0,
                        rx.el.div(
                            rx.foreach(GameState.filtered_games, game_card),
                            class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8",
                        ),
                        rx.el.div(
                            rx.icon("ghost", class_name="h-16 w-16 text-gray-300 mb-4"),
                            rx.el.h3(
                                "No games found",
                                class_name="text-xl font-bold text-gray-900",
                            ),
                            rx.el.p(
                                "Try a different search term or add a new game.",
                                class_name="text-gray-500 mt-2",
                            ),
                            class_name="py-32 flex flex-col items-center justify-center text-center",
                        ),
                    ),
                    class_name="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16",
                ),
            )
        ),
        class_name="min-h-screen bg-gray-50 font-['Inter']",
    )


def rating_buttons(
    options: list[tuple[int, str]], current_val: int, setter
) -> rx.Component:
    return rx.el.div(
        rx.foreach(
            options,
            lambda opt: rx.el.button(
                f"{opt[0]} ({opt[1]})",
                on_click=lambda: setter(opt[0]),
                type="button",
                class_name=rx.cond(
                    current_val == opt[0],
                    "px-3 py-1.5 rounded-lg text-xs font-bold bg-indigo-600 text-white shadow-sm",
                    "px-3 py-1.5 rounded-lg text-xs font-bold bg-gray-100 text-gray-600 hover:bg-gray-200 transition-all",
                ),
            ),
        ),
        class_name="flex flex-wrap gap-2",
    )


def solution_card(sol: SolutionData) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        sol["author_name"], class_name="text-sm font-bold text-gray-900"
                    ),
                    rx.moment(
                        sol["created_at"],
                        from_now=True,
                        class_name="text-[10px] text-gray-400",
                    ),
                    class_name="flex flex-col",
                ),
                rx.el.div(
                    rx.cond(
                        sol["is_workaround"],
                        rx.el.span(
                            "Workaround",
                            class_name="px-2 py-0.5 bg-amber-50 text-amber-600 border border-amber-100 rounded text-[10px] font-bold uppercase",
                        ),
                        rx.el.span(
                            "Fix",
                            class_name="px-2 py-0.5 bg-emerald-50 text-emerald-600 border border-emerald-100 rounded text-[10px] font-bold uppercase",
                        ),
                    ),
                    class_name="flex items-center",
                ),
                class_name="flex justify-between items-start mb-4 border-b border-gray-50 pb-4",
            ),
            rx.el.div(
                dangerously_set_inner_html=sol["parsed_content"],
                class_name="text-gray-600 text-sm leading-relaxed",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.p(
                        "Rate Effectiveness:",
                        class_name="text-[10px] font-bold text-gray-400 uppercase mb-2",
                    ),
                    rx.el.div(
                        rx.foreach(
                            [
                                (0, "No help"),
                                (1, "Bit"),
                                (2, "Sometimes"),
                                (3, "Usually"),
                                (4, "Always"),
                            ],
                            lambda opt: rx.el.button(
                                opt[1],
                                on_click=lambda: BugState.rate_workaround(
                                    sol["id"], sol["bug_id"], opt[0]
                                ),
                                class_name="px-2 py-1 bg-gray-50 hover:bg-indigo-50 hover:text-indigo-600 text-[9px] font-bold rounded border border-gray-100 transition-all",
                            ),
                        ),
                        class_name="flex flex-wrap gap-1",
                    ),
                    class_name="mt-6",
                ),
                class_name="flex flex-col",
            ),
            class_name="p-6",
        ),
        class_name="bg-white rounded-2xl border border-gray-100 shadow-sm overflow-hidden",
    )


def bug_detail() -> rx.Component:
    return rx.el.div(
        navbar(),
        login_modal(),
        register_modal(),
        rx.el.main(
            rx.el.div(
                rx.el.a(
                    rx.el.div(
                        rx.icon("arrow-left", class_name="h-4 w-4 mr-2"),
                        "Back to list",
                        class_name="flex items-center text-sm font-semibold text-gray-500 hover:text-indigo-600 transition-colors mb-8",
                    ),
                    href=f"/game/{BugDetailState.current_game_id}",
                ),
                rx.cond(
                    ~BugDetailState.bug_not_found,
                    rx.el.div(
                        rx.el.div(
                            rx.el.div(
                                rx.el.div(
                                    rx.el.div(
                                        severity_badge(
                                            BugDetailState.current_bug["severity"]
                                        ),
                                        rx.cond(
                                            AuthState.is_moderator
                                            | (
                                                BugDetailState.current_bug[
                                                    "reporter_id"
                                                ]
                                                == AuthState.current_user_id
                                            ),
                                            rx.el.div(
                                                rx.el.button(
                                                    rx.icon(
                                                        "copy",
                                                        class_name="h-4 w-4 mr-2",
                                                    ),
                                                    "Edit",
                                                    on_click=BugDetailState.start_edit_bug,
                                                    class_name="bg-indigo-50 text-indigo-600 hover:bg-indigo-100 px-3 py-1 rounded-lg text-xs font-bold border border-indigo-100 transition-all",
                                                ),
                                                rx.el.button(
                                                    rx.icon(
                                                        "archive",
                                                        class_name="h-4 w-4 mr-2",
                                                    ),
                                                    "Archive",
                                                    on_click=BugState.archive_bug_and_redirect(
                                                        BugDetailState.current_bug["id"]
                                                    ),
                                                    class_name="bg-gray-50 text-gray-500 hover:bg-gray-100 px-3 py-1 rounded-lg text-xs font-bold border border-gray-200 transition-all",
                                                ),
                                                class_name="ml-auto flex items-center gap-2",
                                            ),
                                        ),
                                        class_name="flex items-center gap-2 mb-4",
                                    ),
                                    rx.cond(
                                        BugDetailState.editing_bug,
                                        rx.el.div(
                                            rx.el.input(
                                                default_value=BugDetailState.edit_title,
                                                on_change=BugDetailState.set_edit_title,
                                                class_name="w-full text-3xl font-extrabold text-gray-900 bg-white border border-gray-300 rounded-lg p-2 outline-none focus:ring-2 focus:ring-indigo-500 mb-4",
                                            )
                                        ),
                                        rx.el.h1(
                                            BugDetailState.current_bug["title"],
                                            class_name="text-3xl md:text-4xl font-extrabold text-gray-900 leading-tight mb-4",
                                        ),
                                    ),
                                    rx.el.div(
                                        rx.el.div(
                                            rx.icon(
                                                "user",
                                                class_name="h-4 w-4 text-gray-400",
                                            ),
                                            rx.el.span(
                                                f"Reported by {BugDetailState.current_bug['reporter_name']}",
                                                class_name="text-sm font-medium text-gray-600",
                                            ),
                                            class_name="flex items-center gap-2",
                                        ),
                                        rx.el.div(
                                            rx.icon(
                                                "calendar",
                                                class_name="h-4 w-4 text-gray-400",
                                            ),
                                            rx.moment(
                                                BugDetailState.current_bug[
                                                    "created_at"
                                                ],
                                                format="MMMM Do, YYYY",
                                                class_name="text-sm text-gray-500",
                                            ),
                                            class_name="flex items-center gap-2",
                                        ),
                                        class_name="flex flex-wrap items-center gap-6 mb-8 border-b border-gray-100 pb-8",
                                    ),
                                    rx.el.div(
                                        rx.el.h3(
                                            "How to Reproduce / When Did It Happen",
                                            class_name="text-lg font-bold text-gray-900 mb-3",
                                        ),
                                        rx.cond(
                                            BugDetailState.editing_bug,
                                            rx.el.div(
                                                rx.el.textarea(
                                                    default_value=BugDetailState.edit_how_to_reproduce,
                                                    on_change=BugDetailState.set_edit_how_to_reproduce,
                                                    rows="4",
                                                    class_name="w-full p-4 border border-gray-300 rounded-lg outline-none focus:ring-2 focus:ring-indigo-500",
                                                ),
                                                bbcode_help(),
                                            ),
                                            rx.el.div(
                                                dangerously_set_inner_html=BugDetailState.parsed_how_to_reproduce,
                                                class_name="text-gray-600 leading-relaxed",
                                            ),
                                        ),
                                        class_name="mb-6",
                                    ),
                                    rx.el.div(
                                        rx.el.h3(
                                            "What Happened",
                                            class_name="text-lg font-bold text-gray-900 mb-3",
                                        ),
                                        rx.cond(
                                            BugDetailState.editing_bug,
                                            rx.el.textarea(
                                                default_value=BugDetailState.edit_what_happened,
                                                on_change=BugDetailState.set_edit_what_happened,
                                                rows="3",
                                                class_name="w-full p-4 border border-gray-300 rounded-lg outline-none focus:ring-2 focus:ring-indigo-500",
                                            ),
                                            rx.el.div(
                                                dangerously_set_inner_html=BugDetailState.parsed_what_happened,
                                                class_name="text-gray-600 leading-relaxed",
                                            ),
                                        ),
                                        class_name="mb-6",
                                    ),
                                    rx.el.div(
                                        rx.el.h3(
                                            "What Should Happen",
                                            class_name="text-lg font-bold text-gray-900 mb-3",
                                        ),
                                        rx.cond(
                                            BugDetailState.editing_bug,
                                            rx.el.textarea(
                                                default_value=BugDetailState.edit_what_should_happen,
                                                on_change=BugDetailState.set_edit_what_should_happen,
                                                rows="3",
                                                class_name="w-full p-4 border border-gray-300 rounded-lg outline-none focus:ring-2 focus:ring-indigo-500",
                                            ),
                                            rx.el.div(
                                                dangerously_set_inner_html=BugDetailState.parsed_what_should_happen,
                                                class_name="text-gray-600 leading-relaxed",
                                            ),
                                        ),
                                        class_name="mb-10",
                                    ),
                                    rx.cond(
                                        BugDetailState.editing_bug,
                                        rx.el.div(
                                            rx.el.button(
                                                "Cancel",
                                                on_click=BugDetailState.cancel_edit_bug,
                                                class_name="px-4 py-2 text-gray-500 font-bold hover:bg-gray-100 rounded-lg transition-all",
                                            ),
                                            rx.el.button(
                                                "Save Changes",
                                                on_click=BugDetailState.save_bug_edit,
                                                class_name="px-6 py-2 bg-indigo-600 text-white font-bold rounded-lg shadow-sm hover:bg-indigo-700 transition-all",
                                            ),
                                            class_name="flex justify-end gap-3 mb-10 pb-10 border-b border-gray-100",
                                        ),
                                    ),
                                    rx.el.div(
                                        rx.el.h3(
                                            "Steps to Reproduce (Legacy Format)",
                                            class_name="text-lg font-bold text-gray-900 mb-3",
                                        ),
                                        rx.el.div(
                                            dangerously_set_inner_html=BugDetailState.parsed_steps_to_reproduce,
                                            class_name="bg-gray-50 rounded-xl p-6 text-gray-600 font-mono text-sm leading-relaxed border border-gray-100",
                                        ),
                                        class_name="mb-10 border-b border-gray-50 pb-10",
                                    ),
                                    rx.el.div(
                                        rx.el.h2(
                                            "Solutions & Workarounds",
                                            class_name="text-2xl font-bold text-gray-900 mb-6 flex items-center gap-2",
                                        ),
                                        rx.cond(
                                            BugDetailState.current_solutions.length()
                                            > 0,
                                            rx.el.div(
                                                rx.foreach(
                                                    BugDetailState.current_solutions,
                                                    solution_card,
                                                ),
                                                class_name="space-y-4 mb-10",
                                            ),
                                            rx.el.div(
                                                "No solutions proposed yet. Be the first!",
                                                class_name="bg-gray-50 rounded-2xl py-10 text-center text-gray-400 font-medium border-2 border-dashed border-gray-100 mb-10",
                                            ),
                                        ),
                                        rx.el.div(
                                            rx.el.h3(
                                                "Submit a Solution",
                                                class_name="text-lg font-bold text-gray-900 mb-4",
                                            ),
                                            rx.el.form(
                                                rx.el.div(
                                                    rx.el.input(
                                                        name="author",
                                                        placeholder="Your Name",
                                                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg outline-none focus:ring-2 focus:ring-indigo-500 mb-4",
                                                    ),
                                                    rx.el.textarea(
                                                        name="content",
                                                        placeholder="Describe the fix or workaround...",
                                                        rows="4",
                                                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg outline-none focus:ring-2 focus:ring-indigo-500 mb-4 resize-none",
                                                    ),
                                                    rx.el.div(
                                                        rx.el.label(
                                                            rx.el.input(
                                                                type="checkbox",
                                                                name="is_workaround",
                                                                class_name="mr-2 h-4 w-4 text-indigo-600 rounded border-gray-300 focus:ring-indigo-500",
                                                            ),
                                                            "This is a workaround",
                                                            class_name="text-sm font-medium text-gray-700 flex items-center",
                                                        ),
                                                        rx.el.button(
                                                            "Post Solution",
                                                            type="submit",
                                                            class_name="bg-indigo-600 hover:bg-indigo-700 text-white font-bold px-6 py-2 rounded-lg transition-all shadow-sm",
                                                        ),
                                                        class_name="flex items-center justify-between",
                                                    ),
                                                    class_name="bg-gray-50 p-6 rounded-2xl border border-gray-100 shadow-inner",
                                                ),
                                                on_submit=BugDetailState.submit_solution,
                                                reset_on_submit=True,
                                            ),
                                            class_name="mt-8",
                                        ),
                                        class_name="lg:col-span-2",
                                    ),
                                    rx.el.div(
                                        rx.el.h3(
                                            "Join the Conversation",
                                            class_name="text-lg font-bold text-gray-900 mb-4",
                                        ),
                                        rx.el.a(
                                            rx.el.div(
                                                rx.icon(
                                                    "message-square",
                                                    class_name="h-5 w-5 mr-3",
                                                ),
                                                "Open Discussion Forum →",
                                                class_name="flex items-center justify-center w-full py-4 bg-indigo-50 text-indigo-600 font-bold rounded-2xl border-2 border-dashed border-indigo-200 hover:bg-indigo-100 transition-all",
                                            ),
                                            href=f"/game/{BugDetailState.current_game_id}/bug/{BugDetailState.current_bug['id']}/discuss",
                                            class_name="block mb-10",
                                        ),
                                    ),
                                    class_name="lg:col-span-2",
                                ),
                                rx.el.div(
                                    rx.el.div(
                                        rx.el.h3(
                                            "Community Stats",
                                            class_name="text-sm font-bold text-gray-400 uppercase tracking-widest mb-4",
                                        ),
                                        rx.el.div(
                                            rx.el.div(
                                                rx.el.p(
                                                    "Solutions Found",
                                                    class_name="text-xs text-gray-500",
                                                ),
                                                rx.el.p(
                                                    BugDetailState.current_solutions.length().to_string(),
                                                    class_name="text-xl font-bold text-gray-900",
                                                ),
                                                class_name="bg-white border border-gray-100 rounded-xl p-4 shadow-sm",
                                            ),
                                            rx.el.div(
                                                rx.el.div(
                                                    rx.el.p(
                                                        "Avg Frequency",
                                                        class_name="text-xs text-gray-500",
                                                    ),
                                                    rx.el.p(
                                                        f"{BugDetailState.average_ratings['freq']} / 4",
                                                        class_name="text-xl font-bold text-gray-900",
                                                    ),
                                                    rx.el.div(
                                                        rx.foreach(
                                                            rx.Var.range(5),
                                                            lambda i: rx.el.div(
                                                                rx.el.span(
                                                                    i.to_string(),
                                                                    class_name="text-[8px] text-gray-400 w-2",
                                                                ),
                                                                rx.el.div(
                                                                    class_name="h-1 bg-indigo-500 rounded",
                                                                    style={
                                                                        "width": BugDetailState.average_ratings[
                                                                            "freq_dist"
                                                                        ]
                                                                        .to(list[int])[
                                                                            i
                                                                        ]
                                                                        .to(str)
                                                                        + "px"
                                                                    },
                                                                ),
                                                                class_name="flex items-center gap-1",
                                                            ),
                                                        ),
                                                        class_name="mt-2 space-y-1",
                                                    ),
                                                    class_name="bg-white border border-gray-100 rounded-xl p-4 shadow-sm",
                                                ),
                                                rx.el.div(
                                                    rx.el.p(
                                                        "Avg Criticality",
                                                        class_name="text-xs text-gray-500",
                                                    ),
                                                    rx.el.p(
                                                        f"{BugDetailState.average_ratings['crit']} / 4",
                                                        class_name="text-xl font-bold text-gray-900",
                                                    ),
                                                    rx.el.div(
                                                        rx.foreach(
                                                            rx.Var.range(5),
                                                            lambda i: rx.el.div(
                                                                rx.el.span(
                                                                    i.to_string(),
                                                                    class_name="text-[8px] text-gray-400 w-2",
                                                                ),
                                                                rx.el.div(
                                                                    class_name="h-1 bg-red-500 rounded",
                                                                    style={
                                                                        "width": BugDetailState.average_ratings[
                                                                            "crit_dist"
                                                                        ]
                                                                        .to(list[int])[
                                                                            i
                                                                        ]
                                                                        .to(str)
                                                                        + "px"
                                                                    },
                                                                ),
                                                                class_name="flex items-center gap-1",
                                                            ),
                                                        ),
                                                        class_name="mt-2 space-y-1",
                                                    ),
                                                    class_name="bg-white border border-gray-100 rounded-xl p-4 shadow-sm",
                                                ),
                                            ),
                                            rx.el.p(
                                                f"Based on {BugDetailState.average_ratings['count']} ratings",
                                                class_name="text-[10px] text-gray-400 font-medium mt-1",
                                            ),
                                            class_name="grid grid-cols-1 gap-4",
                                        ),
                                        class_name="bg-gray-50 p-6 rounded-2xl border border-gray-100 mb-6",
                                    ),
                                    rx.el.div(
                                        rx.el.h3(
                                            "Rate This Bug",
                                            class_name="text-sm font-bold text-gray-400 uppercase tracking-widest mb-4",
                                        ),
                                        rx.el.div(
                                            rx.el.p(
                                                "⚠️ Rate how often this bug occurs in the specific situation described. If you haven't experienced this situation (e.g., you only play singleplayer and this is a multiplayer bug), please don't rate.",
                                                class_name="text-[10px] text-amber-600 bg-amber-50 p-2 rounded-lg mb-4 leading-relaxed",
                                            ),
                                            rx.el.div(
                                                rx.el.label(
                                                    "Frequency",
                                                    class_name="text-xs font-bold text-gray-700 mb-1 block",
                                                ),
                                                rating_buttons(
                                                    [
                                                        (0, "never"),
                                                        (1, "~25%"),
                                                        (2, "~50%"),
                                                        (3, "~75%"),
                                                        (4, "every time"),
                                                    ],
                                                    BugDetailState.frequency_input,
                                                    BugDetailState.rate_frequency,
                                                ),
                                                rx.el.p(
                                                    "How often does this happen?",
                                                    class_name="text-[10px] text-gray-500 mt-1",
                                                ),
                                                class_name="mb-5",
                                            ),
                                            rx.el.div(
                                                rx.el.label(
                                                    "Severity",
                                                    class_name="text-xs font-bold text-gray-700 mb-1 block",
                                                ),
                                                rating_buttons(
                                                    [
                                                        (0, "no bug"),
                                                        (1, "low"),
                                                        (2, "middle"),
                                                        (3, "high"),
                                                        (4, "unplayable"),
                                                    ],
                                                    BugDetailState.criticality_input,
                                                    BugDetailState.rate_criticality,
                                                ),
                                                rx.el.p(
                                                    "How critical is this?",
                                                    class_name="text-[10px] text-gray-500 mt-1",
                                                ),
                                                class_name="mb-6",
                                            ),
                                            class_name="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm",
                                        ),
                                        class_name="mb-6",
                                    ),
                                    class_name="flex flex-col",
                                ),
                                class_name="grid grid-cols-1 lg:grid-cols-3 gap-12",
                            ),
                            class_name="bg-white rounded-3xl p-8 md:p-12 shadow-sm border border-gray-100",
                        ),
                        class_name="w-full",
                    ),
                    rx.el.div(
                        rx.icon(
                            "circle_alert", class_name="h-12 w-12 text-red-300 mb-4"
                        ),
                        rx.el.h2(
                            "Bug not found",
                            class_name="text-xl font-bold text-gray-900",
                        ),
                        rx.el.p(
                            "The bug report you're looking for doesn't exist or has been removed.",
                            class_name="text-gray-500 mt-2",
                        ),
                        rx.el.a(
                            "Return to bug directory",
                            href=f"/game/{BugDetailState.current_game_id}",
                            class_name="mt-6 text-indigo-600 font-bold hover:underline",
                        ),
                        class_name="flex flex-col items-center justify-center py-32 text-center",
                    ),
                ),
                class_name="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-12",
            )
        ),
        class_name="min-h-screen bg-gray-50 font-['Inter']",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)


def stat_card(label: str, value: int, icon_name: str, color: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon_name, class_name=f"h-5 w-5 text-{color}-600"),
            class_name=f"p-2 rounded-lg bg-{color}-50",
        ),
        rx.el.div(
            rx.el.p(
                label,
                class_name="text-xs font-bold text-gray-400 uppercase tracking-widest",
            ),
            rx.el.h3(value.to_string(), class_name="text-2xl font-black text-gray-900"),
        ),
        class_name="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm flex items-center gap-4",
    )


def dashboard_page() -> rx.Component:
    return rx.el.div(
        navbar(),
        login_modal(),
        register_modal(),
        rx.el.main(
            rx.el.div(
                rx.el.h1(
                    "Dashboard", class_name="text-3xl font-black text-gray-900 mb-8"
                ),
                rx.el.div(
                    stat_card(
                        "Total Reports", DashboardState.stats["total"], "list", "indigo"
                    ),
                    stat_card(
                        "Open Issues",
                        DashboardState.stats["open"],
                        "circle_alert",
                        "blue",
                    ),
                    stat_card(
                        "Critical Bugs",
                        DashboardState.stats["critical"],
                        "flame",
                        "red",
                    ),
                    stat_card(
                        "Resolved",
                        DashboardState.stats["resolved"],
                        "circle_check",
                        "emerald",
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.h3(
                            "Severity Distribution",
                            class_name="text-sm font-bold text-gray-400 uppercase mb-6",
                        ),
                        rx.el.div(
                            rx.recharts.pie_chart(
                                rx.recharts.pie(
                                    data=DashboardState.severity_distribution,
                                    data_key="value",
                                    name_key="name",
                                    inner_radius=60,
                                    outer_radius=80,
                                    padding_angle=5,
                                    label=True,
                                    stroke="#fff",
                                    stroke_width=2,
                                ),
                                rx.recharts.tooltip(),
                                height=250,
                                width="100%",
                            ),
                            class_name="flex items-center justify-center",
                        ),
                        class_name="bg-white p-6 rounded-3xl border border-gray-100 shadow-sm",
                    ),
                    rx.el.div(
                        rx.el.h3(
                            "Status Distribution",
                            class_name="text-sm font-bold text-gray-400 uppercase mb-6",
                        ),
                        rx.recharts.bar_chart(
                            rx.recharts.cartesian_grid(
                                stroke_dasharray="3 3", vertical=False
                            ),
                            rx.recharts.x_axis(
                                data_key="name",
                                axis_line=False,
                                tick_line=False,
                                custom_attrs={"fontSize": 12},
                            ),
                            rx.recharts.y_axis(
                                axis_line=False,
                                tick_line=False,
                                custom_attrs={"fontSize": 12},
                            ),
                            rx.recharts.tooltip(cursor=False),
                            rx.recharts.bar(
                                data_key="value", fill="#6366f1", radius=[4, 4, 0, 0]
                            ),
                            data=DashboardState.status_distribution,
                            width="100%",
                            height=250,
                        ),
                        class_name="bg-white p-6 rounded-3xl border border-gray-100 shadow-sm",
                    ),
                    class_name="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.h3(
                            "Top Impacting Areas",
                            class_name="text-sm font-bold text-gray-400 uppercase mb-6",
                        ),
                        rx.recharts.bar_chart(
                            rx.recharts.x_axis(
                                data_key="name",
                                axis_line=False,
                                tick_line=False,
                                custom_attrs={"fontSize": 12},
                            ),
                            rx.recharts.y_axis(
                                axis_line=False,
                                tick_line=False,
                                custom_attrs={"fontSize": 12},
                            ),
                            rx.recharts.bar(
                                data_key="value",
                                fill="#8b5cf6",
                                radius=[0, 4, 4, 0],
                                layout="vertical",
                            ),
                            rx.recharts.tooltip(),
                            data=DashboardState.top_tags,
                            layout="vertical",
                            width="100%",
                            height=250,
                        ),
                        class_name="bg-white p-6 rounded-3xl border border-gray-100 shadow-sm lg:col-span-1",
                    ),
                    rx.el.div(
                        rx.el.h3(
                            "Recent Activity",
                            class_name="text-sm font-bold text-gray-400 uppercase mb-6",
                        ),
                        rx.el.div(
                            rx.foreach(
                                DashboardState.recent_bugs,
                                lambda bug: rx.el.div(
                                    rx.el.div(
                                        rx.el.p(
                                            bug["title"],
                                            class_name="text-sm font-bold text-gray-900 line-clamp-1",
                                        ),
                                        rx.el.div(
                                            rx.el.span(
                                                f"Reported by {bug['reporter_name']}",
                                                class_name="text-[10px] text-gray-400",
                                            ),
                                            rx.moment(
                                                bug["created_at"],
                                                from_now=True,
                                                class_name="text-[10px] text-gray-300 ml-2",
                                            ),
                                            class_name="flex items-center mt-1",
                                        ),
                                        class_name="flex-1",
                                    ),
                                    severity_badge(bug["severity"]),
                                    class_name="flex items-center gap-4 py-3 border-b border-gray-50 last:border-0",
                                ),
                            ),
                            class_name="flex flex-col",
                        ),
                        class_name="bg-white p-6 rounded-3xl border border-gray-100 shadow-sm lg:col-span-1",
                    ),
                    class_name="grid grid-cols-1 lg:grid-cols-2 gap-8",
                ),
                class_name="max-w-7xl mx-auto px-4 py-10",
            )
        ),
        class_name="min-h-screen bg-gray-50 font-['Inter']",
    )


def admin_page() -> rx.Component:
    return rx.el.div(
        navbar(),
        login_modal(),
        register_modal(),
        rx.el.main(
            rx.cond(
                AuthState.is_admin,
                rx.el.div(
                    rx.el.h1(
                        "User Management",
                        class_name="text-3xl font-black text-gray-900 mb-8",
                    ),
                    rx.el.div(
                        rx.el.h2(
                            "Review Tag Suggestions",
                            class_name="text-xl font-bold mb-4",
                        ),
                        rx.cond(
                            BugState.suggested_tags.length() > 0,
                            rx.el.div(
                                rx.foreach(
                                    BugState.suggested_tags,
                                    lambda sugg: rx.cond(
                                        sugg["status"] == "pending",
                                        rx.el.div(
                                            rx.el.div(
                                                rx.el.p(
                                                    sugg["name"], class_name="font-bold"
                                                ),
                                                rx.el.p(
                                                    f"Category: {sugg['suggested_category']}",
                                                    class_name="text-sm text-gray-500",
                                                ),
                                                rx.el.p(
                                                    f"By: {sugg['suggested_by']}",
                                                    class_name="text-xs text-gray-400",
                                                ),
                                            ),
                                            rx.el.div(
                                                rx.el.button(
                                                    "Approve",
                                                    on_click=lambda: BugState.approve_tag_suggestion(
                                                        sugg["id"]
                                                    ),
                                                    class_name="bg-emerald-100 text-emerald-700 px-3 py-1 rounded text-xs font-bold mr-2",
                                                ),
                                                rx.el.button(
                                                    "Reject",
                                                    on_click=lambda: BugState.reject_tag_suggestion(
                                                        sugg["id"]
                                                    ),
                                                    class_name="bg-red-100 text-red-700 px-3 py-1 rounded text-xs font-bold",
                                                ),
                                            ),
                                            class_name="flex items-center justify-between p-4 bg-white border rounded-xl mb-2",
                                        ),
                                        rx.fragment(),
                                    ),
                                )
                            ),
                            rx.el.p(
                                "No pending suggestions.",
                                class_name="text-gray-500 italic",
                            ),
                        ),
                        class_name="mb-12 bg-gray-50 p-6 rounded-2xl",
                    ),
                    rx.el.div(
                        rx.el.table(
                            rx.el.thead(
                                rx.el.tr(
                                    rx.el.th(
                                        "Username",
                                        class_name="text-left p-4 text-sm font-semibold text-gray-600 border-b border-gray-200",
                                    ),
                                    rx.el.th(
                                        "Role",
                                        class_name="text-left p-4 text-sm font-semibold text-gray-600 border-b border-gray-200",
                                    ),
                                    rx.el.th(
                                        "Status",
                                        class_name="text-left p-4 text-sm font-semibold text-gray-600 border-b border-gray-200",
                                    ),
                                    rx.el.th(
                                        "Actions",
                                        class_name="text-right p-4 text-sm font-semibold text-gray-600 border-b border-gray-200",
                                    ),
                                ),
                                class_name="bg-gray-50",
                            ),
                            rx.el.tbody(
                                rx.foreach(
                                    AuthState.users,
                                    lambda user: rx.el.tr(
                                        rx.el.td(
                                            user["username"],
                                            class_name="p-4 text-sm font-medium text-gray-900 border-b border-gray-100",
                                        ),
                                        rx.el.td(
                                            rx.el.span(
                                                user["role"].title(),
                                                class_name=rx.match(
                                                    user["role"],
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
                                            class_name="p-4 border-b border-gray-100",
                                        ),
                                        rx.el.td(
                                            rx.cond(
                                                user["is_banned"],
                                                rx.el.span(
                                                    "Banned",
                                                    class_name="px-2 py-1 rounded-full text-xs font-bold bg-red-100 text-red-700",
                                                ),
                                                rx.el.span(
                                                    "Active",
                                                    class_name="px-2 py-1 rounded-full text-xs font-bold bg-emerald-100 text-emerald-700",
                                                ),
                                            ),
                                            class_name="p-4 border-b border-gray-100",
                                        ),
                                        rx.el.td(
                                            rx.cond(
                                                user["id"] != AuthState.current_user_id,
                                                rx.el.div(
                                                    rx.cond(
                                                        user["role"] == "user",
                                                        rx.el.button(
                                                            "Promote to Mod",
                                                            on_click=lambda: AuthState.promote_user(
                                                                user["id"]
                                                            ),
                                                            class_name="px-3 py-1 bg-indigo-50 text-indigo-600 rounded text-xs font-bold hover:bg-indigo-100 transition-colors",
                                                        ),
                                                        rx.cond(
                                                            user["role"] == "moderator",
                                                            rx.el.button(
                                                                "Demote to User",
                                                                on_click=lambda: AuthState.demote_user(
                                                                    user["id"]
                                                                ),
                                                                class_name="px-3 py-1 bg-orange-50 text-orange-600 rounded text-xs font-bold hover:bg-orange-100 transition-colors",
                                                            ),
                                                            rx.fragment(),
                                                        ),
                                                    ),
                                                    rx.el.button(
                                                        rx.cond(
                                                            user["is_banned"],
                                                            "Unban",
                                                            "Ban",
                                                        ),
                                                        on_click=lambda: AuthState.toggle_ban_user(
                                                            user["id"]
                                                        ),
                                                        class_name=rx.cond(
                                                            user["is_banned"],
                                                            "px-3 py-1 bg-gray-100 text-gray-700 rounded text-xs font-bold hover:bg-gray-200 transition-colors",
                                                            "px-3 py-1 bg-red-50 text-red-600 rounded text-xs font-bold hover:bg-red-100 transition-colors",
                                                        ),
                                                    ),
                                                    class_name="flex justify-end gap-2",
                                                ),
                                                rx.el.span(
                                                    "You",
                                                    class_name="text-xs font-semibold text-gray-400 italic block text-right",
                                                ),
                                            ),
                                            class_name="p-4 border-b border-gray-100",
                                        ),
                                        class_name="hover:bg-gray-50 transition-colors",
                                    ),
                                )
                            ),
                            class_name="w-full table-auto border-collapse",
                        ),
                        class_name="bg-white rounded-2xl border border-gray-200 shadow-sm overflow-hidden",
                    ),
                    class_name="max-w-5xl mx-auto px-4 py-12",
                ),
                rx.el.div(
                    rx.el.h2(
                        "Access Denied",
                        class_name="text-2xl font-bold text-red-600 mb-2",
                    ),
                    rx.el.p(
                        "You must be an administrator to view this page.",
                        class_name="text-gray-600",
                    ),
                    class_name="flex flex-col items-center justify-center py-32",
                ),
            )
        ),
        class_name="min-h-screen bg-gray-50 font-['Inter']",
    )


def archive_page() -> rx.Component:
    return rx.el.div(
        navbar(),
        login_modal(),
        register_modal(),
        rx.el.main(
            rx.el.div(
                rx.el.h1(
                    "Archived Bugs", class_name="text-3xl font-black text-gray-900 mb-8"
                ),
                rx.cond(
                    BugState.archived_bugs.length() > 0,
                    rx.el.div(
                        rx.foreach(
                            BugState.archived_bugs,
                            lambda bug: rx.el.div(
                                rx.el.div(
                                    rx.el.h3(
                                        bug["title"],
                                        class_name="text-lg font-bold text-gray-900 mb-1",
                                    ),
                                    rx.el.div(
                                        severity_badge(bug["severity"]),
                                        rx.el.span(
                                            f"Reported by {bug['reporter_name']}",
                                            class_name="text-xs text-gray-500 font-medium",
                                        ),
                                        rx.moment(
                                            bug["created_at"],
                                            format="MMM Do, YYYY",
                                            class_name="text-xs text-gray-400",
                                        ),
                                        class_name="flex items-center gap-4 mt-2",
                                    ),
                                    class_name="flex-1",
                                ),
                                rx.cond(
                                    AuthState.is_moderator,
                                    rx.el.div(
                                        rx.el.button(
                                            "Restore",
                                            on_click=lambda: BugState.restore_bug(
                                                bug["id"]
                                            ),
                                            class_name="px-4 py-2 bg-white text-indigo-600 border border-indigo-200 hover:bg-indigo-50 rounded-lg text-sm font-bold shadow-sm transition-all",
                                        ),
                                        rx.cond(
                                            AuthState.is_admin,
                                            rx.el.button(
                                                "Permanently Delete",
                                                on_click=lambda: BugState.permanent_delete_bug(
                                                    bug["id"]
                                                ),
                                                class_name="px-4 py-2 bg-red-50 text-red-600 hover:bg-red-100 rounded-lg text-sm font-bold shadow-sm transition-all",
                                            ),
                                        ),
                                        class_name="flex items-center gap-3",
                                    ),
                                ),
                                class_name="flex flex-col sm:flex-row sm:items-center justify-between bg-white p-6 rounded-2xl border border-gray-200 shadow-sm gap-4",
                            ),
                        ),
                        class_name="flex flex-col gap-4",
                    ),
                    rx.el.div(
                        rx.icon("archive", class_name="h-12 w-12 text-gray-300 mb-4"),
                        rx.el.h3(
                            "Archive Empty",
                            class_name="text-lg font-semibold text-gray-900",
                        ),
                        rx.el.p(
                            "There are currently no archived bugs.",
                            class_name="text-gray-500 mt-1",
                        ),
                        class_name="bg-white border-2 border-dashed border-gray-200 rounded-3xl py-24 flex flex-col items-center text-center px-6",
                    ),
                ),
                class_name="max-w-5xl mx-auto px-4 py-12",
            )
        ),
        class_name="min-h-screen bg-gray-50 font-['Inter']",
    )


def discuss_page() -> rx.Component:
    return rx.el.div(
        navbar(),
        login_modal(),
        register_modal(),
        rx.el.main(
            rx.el.div(
                rx.el.a(
                    rx.el.div(
                        rx.icon("arrow-left", class_name="h-4 w-4 mr-2"),
                        "Back to bug detail",
                        class_name="flex items-center text-sm font-semibold text-gray-500 hover:text-indigo-600 transition-colors mb-6",
                    ),
                    href=f"/game/{DiscussionState.current_game_id}/bug/{DiscussionState.current_bug_id}",
                ),
                rx.el.div(
                    rx.el.h1(
                        "Discussion",
                        class_name="text-3xl font-black text-gray-900 mb-2",
                    ),
                    rx.el.p(
                        f"{DiscussionState.post_count} posts in this thread",
                        class_name="text-sm text-gray-500 font-medium",
                    ),
                    class_name="mb-8",
                ),
                rx.cond(
                    DiscussionState.current_posts.length() > 0,
                    rx.el.div(
                        rx.foreach(
                            DiscussionState.current_posts,
                            lambda post: rx.el.div(
                                rx.el.div(
                                    rx.el.div(
                                        rx.el.span(
                                            post["author_name"],
                                            class_name="font-bold text-sm text-gray-900",
                                        ),
                                        rx.moment(
                                            post["created_at"],
                                            from_now=True,
                                            class_name="text-xs text-gray-400 ml-2",
                                        ),
                                        class_name="flex items-center",
                                    ),
                                    rx.cond(
                                        AuthState.is_moderator
                                        | (
                                            post["author_id"]
                                            == AuthState.current_user_id
                                        ),
                                        rx.el.div(
                                            rx.el.button(
                                                rx.icon("copy", class_name="h-4 w-4"),
                                                on_click=lambda: DiscussionState.start_edit_post(
                                                    post["id"], post["content"]
                                                ),
                                                class_name="text-indigo-400 hover:text-indigo-600 transition-colors mr-2",
                                            ),
                                            rx.el.button(
                                                rx.icon("trash", class_name="h-4 w-4"),
                                                on_click=lambda: DiscussionState.delete_post(
                                                    post["id"]
                                                ),
                                                class_name="text-red-400 hover:text-red-600 transition-colors",
                                            ),
                                        ),
                                        rx.fragment(),
                                    ),
                                    class_name="flex items-center justify-between mb-2",
                                ),
                                rx.cond(
                                    DiscussionState.editing_post_id == post["id"],
                                    rx.el.div(
                                        rx.el.textarea(
                                            default_value=DiscussionState.edit_post_content,
                                            on_change=DiscussionState.set_edit_post_content,
                                            class_name="w-full p-3 border border-gray-300 rounded-lg outline-none focus:ring-2 focus:ring-indigo-500 mb-2",
                                        ),
                                        rx.el.div(
                                            rx.el.button(
                                                "Cancel",
                                                on_click=DiscussionState.cancel_edit_post,
                                                class_name="text-xs font-bold text-gray-500 mr-3",
                                            ),
                                            rx.el.button(
                                                "Save",
                                                on_click=DiscussionState.save_post_edit,
                                                class_name="text-xs font-bold text-indigo-600",
                                            ),
                                            class_name="flex justify-end",
                                        ),
                                    ),
                                    rx.el.p(
                                        post["content"],
                                        class_name="text-sm text-gray-700 whitespace-pre-wrap leading-relaxed",
                                    ),
                                ),
                                class_name="bg-white p-5 rounded-2xl border border-gray-200 shadow-sm mb-4",
                            ),
                        ),
                        class_name="mb-8",
                    ),
                    rx.el.div(
                        rx.icon(
                            "message-square", class_name="h-12 w-12 text-gray-300 mb-4"
                        ),
                        rx.el.h3(
                            "No discussion yet",
                            class_name="text-lg font-bold text-gray-900",
                        ),
                        rx.el.p("Start the conversation!", class_name="text-gray-500"),
                        class_name="py-24 text-center border-2 border-dashed border-gray-200 rounded-2xl mb-8 flex flex-col items-center justify-center",
                    ),
                ),
                rx.el.div(
                    rx.el.h3(
                        "Post a reply",
                        class_name="text-lg font-bold text-gray-900 mb-4",
                    ),
                    rx.cond(
                        AuthState.is_logged_in,
                        rx.el.form(
                            rx.el.textarea(
                                name="content",
                                placeholder="What are your thoughts?",
                                rows="4",
                                class_name="w-full p-4 border border-gray-300 rounded-xl focus:ring-2 focus:ring-indigo-500 outline-none resize-none mb-4",
                            ),
                            rx.el.div(
                                rx.el.button(
                                    "Post Reply",
                                    type="submit",
                                    class_name="bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-2 px-6 rounded-lg shadow-sm transition-all",
                                ),
                                class_name="flex justify-end",
                            ),
                            on_submit=DiscussionState.post_reply,
                            reset_on_submit=True,
                        ),
                        rx.el.div(
                            "Please log in to participate in the discussion.",
                            class_name="bg-gray-100 p-4 rounded-xl text-center text-sm font-medium text-gray-600",
                        ),
                    ),
                    class_name="bg-gray-50 p-6 rounded-2xl border border-gray-100",
                ),
                class_name="max-w-4xl mx-auto px-4 py-12",
            )
        ),
        class_name="min-h-screen bg-gray-50 font-['Inter']",
    )


app.add_page(index, route="/")
app.add_page(
    game_bug_directory,
    route="/game/[game_id]",
    on_load=[GameState.load_game_page, BugState.load_game_bugs],
)
app.add_page(dashboard_page, route="/dashboard")
app.add_page(
    bug_detail, route="/game/[game_id]/bug/[bug_id]", on_load=BugDetailState.load_bug
)
app.add_page(
    discuss_page,
    route="/game/[game_id]/bug/[bug_id]/discuss",
    on_load=DiscussionState.load_discussion,
)
app.add_page(admin_page, route="/admin")
app.add_page(archive_page, route="/archive")