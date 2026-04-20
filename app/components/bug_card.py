import reflex as rx
from app.states.bug_state import BugState, BugData
from app.components.badges import severity_badge, tag_pill_styled


def stats_summary(bug: BugData) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("star", class_name="h-3 w-3 text-amber-400"),
                rx.cond(
                    BugState.bug_rating_stats.contains(bug["id"]),
                    rx.el.div(
                        rx.cond(
                            BugState.bug_rating_stats[bug["id"]]["has_ratings"],
                            rx.el.span(
                                f"F:{BugState.bug_rating_stats[bug['id']]['avg_freq']} C:{BugState.bug_rating_stats[bug['id']]['avg_crit']}",
                                class_name="ml-1",
                            ),
                            rx.el.span("N/A", class_name="ml-1"),
                        ),
                        class_name="relative group",
                    ),
                    rx.el.span("N/A", class_name="ml-1"),
                ),
                rx.cond(
                    BugState.bug_rating_stats.contains(bug["id"])
                    & BugState.bug_rating_stats[bug["id"]]["has_ratings"],
                    rx.el.div(
                        rx.el.div(
                            rx.el.p(
                                "Frequency Distribution",
                                class_name="text-[10px] font-bold text-gray-700 mb-1",
                            ),
                            rx.el.div(
                                rx.foreach(
                                    rx.Var.range(5),
                                    lambda i: rx.el.span(
                                        f"{i}:{BugState.bug_rating_stats[bug['id']]['freq_dist'].to(list[int])[i]} ",
                                        class_name="mr-2",
                                    ),
                                ),
                                class_name="text-[9px] text-gray-500 mb-2",
                            ),
                            rx.el.p(
                                "Criticality Distribution",
                                class_name="text-[10px] font-bold text-gray-700 mb-1",
                            ),
                            rx.el.div(
                                rx.foreach(
                                    rx.Var.range(5),
                                    lambda i: rx.el.span(
                                        f"{i}:{BugState.bug_rating_stats[bug['id']]['crit_dist'].to(list[int])[i]} ",
                                        class_name="mr-2",
                                    ),
                                ),
                                class_name="text-[9px] text-gray-500 mb-2",
                            ),
                            rx.el.p(
                                f"Based on {BugState.bug_rating_stats[bug['id']]['count']} ratings",
                                class_name="text-[9px] italic text-gray-400",
                            ),
                            class_name="absolute bottom-full left-0 mb-2 p-3 bg-white border border-gray-100 shadow-xl rounded-xl z-10 w-48 hidden group-hover:block transition-all",
                        ),
                        class_name="contents",
                    ),
                ),
                class_name="flex items-center text-[10px] text-gray-400 font-bold group relative",
            )
        ),
        rx.el.div(
            rx.icon("lightbulb", class_name="h-3 w-3 text-indigo-400"),
            rx.el.span(
                rx.cond(
                    BugState.solutions.contains(bug["id"]),
                    BugState.solutions[bug["id"]].length().to_string(),
                    "0",
                ),
                class_name="ml-1",
            ),
            class_name="flex items-center text-[10px] text-gray-400 font-bold",
        ),
        class_name="flex items-center gap-3",
    )


def bug_card(bug: BugData) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        severity_badge(bug["severity"]),
                        class_name="flex items-center gap-2",
                    ),
                    stats_summary(bug),
                    class_name="flex items-center justify-between mb-3",
                ),
                rx.el.h3(
                    bug["title"],
                    class_name="text-lg font-bold text-gray-900 line-clamp-1 mb-1",
                ),
                rx.el.p(
                    bug["what_happened"],
                    class_name="text-sm text-gray-500 line-clamp-2 mb-4 h-10",
                ),
                rx.el.div(
                    rx.foreach(bug["tag_ids"], tag_pill_styled),
                    class_name="flex flex-wrap gap-1 mb-4",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.p(
                            f"By {bug['reporter_name']}",
                            class_name="text-xs text-gray-400 font-medium",
                        ),
                        rx.moment(
                            bug["created_at"],
                            from_now=True,
                            class_name="text-[10px] text-gray-400",
                        ),
                        class_name="flex flex-col",
                    ),
                    rx.el.div(
                        rx.icon(
                            "chevron-right",
                            class_name="h-5 w-5 text-gray-300 group-hover:text-indigo-400 transition-colors",
                        )
                    ),
                    class_name="flex items-center justify-between border-t border-gray-50 pt-4 mt-auto",
                ),
                class_name="flex flex-col h-full",
            ),
            class_name="p-5",
        ),
        on_click=rx.redirect(f"/game/{bug['game_id']}/bug/{bug['id']}"),
        class_name="group bg-white rounded-xl border border-gray-100 shadow-sm hover:shadow-md hover:border-indigo-100 transition-all cursor-pointer overflow-hidden flex flex-col h-full",
    )