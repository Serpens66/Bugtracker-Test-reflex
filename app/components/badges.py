import reflex as rx


def severity_badge(severity: str) -> rx.Component:
    return rx.el.span(
        severity.upper(),
        class_name=rx.match(
            severity,
            (
                "critical",
                "px-2.5 py-0.5 rounded-full text-xs font-bold bg-red-100 text-red-700 border border-red-200",
            ),
            (
                "high",
                "px-2.5 py-0.5 rounded-full text-xs font-bold bg-orange-100 text-orange-700 border border-orange-200",
            ),
            (
                "medium",
                "px-2.5 py-0.5 rounded-full text-xs font-bold bg-yellow-100 text-yellow-700 border border-yellow-200",
            ),
            (
                "low",
                "px-2.5 py-0.5 rounded-full text-xs font-bold bg-green-100 text-green-700 border border-green-200",
            ),
            "px-2.5 py-0.5 rounded-full text-xs font-bold bg-gray-100 text-gray-700",
        ),
    )


def tag_pill_styled(tag_id: str) -> rx.Component:
    from app.states.bug_state import BugState

    def tag_render(tag: dict):
        return rx.el.span(
            tag["name"],
            class_name=rx.match(
                tag["color"],
                (
                    "blue",
                    "px-2 py-0.5 rounded-md text-[10px] font-bold bg-blue-50 text-blue-600 border border-blue-100 uppercase",
                ),
                (
                    "purple",
                    "px-2 py-0.5 rounded-md text-[10px] font-bold bg-purple-50 text-purple-600 border border-purple-100 uppercase",
                ),
                (
                    "red",
                    "px-2 py-0.5 rounded-md text-[10px] font-bold bg-red-50 text-red-600 border border-red-100 uppercase",
                ),
                (
                    "green",
                    "px-2 py-0.5 rounded-md text-[10px] font-bold bg-emerald-50 text-emerald-600 border border-emerald-100 uppercase",
                ),
                (
                    "amber",
                    "px-2 py-0.5 rounded-md text-[10px] font-bold bg-amber-50 text-amber-600 border border-amber-100 uppercase",
                ),
                (
                    "pink",
                    "px-2 py-0.5 rounded-md text-[10px] font-bold bg-pink-50 text-pink-600 border border-pink-100 uppercase",
                ),
                (
                    "cyan",
                    "px-2 py-0.5 rounded-md text-[10px] font-bold bg-cyan-50 text-cyan-600 border border-cyan-100 uppercase",
                ),
                (
                    "indigo",
                    "px-2 py-0.5 rounded-md text-[10px] font-bold bg-indigo-50 text-indigo-600 border border-indigo-100 uppercase",
                ),
                "px-2 py-0.5 rounded-md text-[10px] font-bold bg-gray-50 text-gray-600 border border-gray-100 uppercase",
            ),
        )

    return rx.foreach(
        BugState.tags, lambda t: rx.cond(t["id"] == tag_id, tag_render(t))
    )