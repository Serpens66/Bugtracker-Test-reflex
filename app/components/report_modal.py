import reflex as rx
from app.states.bug_state import BugState
from app.components.bbcode_text import bbcode_help


def report_modal() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.el.h2(
                            "Report a New Bug",
                            class_name="text-2xl font-bold text-gray-900",
                        ),
                        rx.el.p(
                            "Help us improve by providing detailed information about the issue.",
                            class_name="text-sm text-gray-500 mt-1",
                        ),
                        class_name="mb-6",
                    ),
                    rx.el.form(
                        rx.el.div(
                            rx.el.label(
                                "Bug Title",
                                class_name="block text-sm font-semibold text-gray-700 mb-1",
                            ),
                            rx.el.input(
                                name="title",
                                placeholder="Briefly describe the issue",
                                class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 outline-none transition-all",
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Severity",
                                class_name="block text-sm font-semibold text-gray-700 mb-1",
                            ),
                            rx.el.select(
                                rx.el.option("Low", value="low"),
                                rx.el.option("Medium", value="medium"),
                                rx.el.option("High", value="high"),
                                rx.el.option("Critical", value="critical"),
                                name="severity",
                                class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none bg-white appearance-none mb-4",
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "How to reproduce / When did it happen",
                                class_name="block text-sm font-semibold text-gray-700 mb-1",
                            ),
                            rx.el.textarea(
                                name="how_to_reproduce",
                                placeholder="Describe the steps or situation...",
                                rows="4",
                                class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none resize-none",
                            ),
                            bbcode_help(),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "What happened",
                                class_name="block text-sm font-semibold text-gray-700 mb-1",
                            ),
                            rx.el.textarea(
                                name="what_happened",
                                placeholder="What did you observe?",
                                rows="3",
                                class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none resize-none",
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "What should happen (optional)",
                                class_name="block text-sm font-semibold text-gray-700 mb-1",
                            ),
                            rx.el.textarea(
                                name="what_should_happen",
                                placeholder="Expected behavior...",
                                rows="3",
                                class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 outline-none resize-none",
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Platform",
                                class_name="block text-sm font-semibold text-gray-700 mb-2",
                            ),
                            rx.el.div(
                                rx.foreach(
                                    BugState.platform_tags,
                                    lambda t: rx.el.button(
                                        t["name"],
                                        type="button",
                                        on_click=lambda: BugState.toggle_tag_selection(
                                            t["id"]
                                        ),
                                        class_name=rx.cond(
                                            BugState.selected_tag_ids.contains(t["id"]),
                                            "px-3 py-1 rounded-full text-xs font-bold bg-blue-600 text-white",
                                            "px-3 py-1 rounded-full text-xs font-bold bg-gray-100 text-gray-600 hover:bg-gray-200",
                                        ),
                                    ),
                                ),
                                class_name="flex flex-wrap gap-2 mb-4",
                            ),
                            rx.el.label(
                                "Mode",
                                class_name="block text-sm font-semibold text-gray-700 mb-2",
                            ),
                            rx.el.div(
                                rx.foreach(
                                    BugState.mode_tags,
                                    lambda t: rx.el.button(
                                        t["name"],
                                        type="button",
                                        on_click=lambda: BugState.toggle_tag_selection(
                                            t["id"]
                                        ),
                                        class_name=rx.cond(
                                            BugState.selected_tag_ids.contains(t["id"]),
                                            "px-3 py-1 rounded-full text-xs font-bold bg-green-600 text-white",
                                            "px-3 py-1 rounded-full text-xs font-bold bg-gray-100 text-gray-600 hover:bg-gray-200",
                                        ),
                                    ),
                                ),
                                class_name="flex flex-wrap gap-2 mb-4",
                            ),
                            rx.el.label(
                                "Bug Type",
                                class_name="block text-sm font-semibold text-gray-700 mb-2",
                            ),
                            rx.el.div(
                                rx.foreach(
                                    BugState.bugtype_tags,
                                    lambda t: rx.el.button(
                                        t["name"],
                                        type="button",
                                        on_click=lambda: BugState.toggle_tag_selection(
                                            t["id"]
                                        ),
                                        class_name=rx.cond(
                                            BugState.selected_tag_ids.contains(t["id"]),
                                            "px-3 py-1 rounded-full text-xs font-bold bg-purple-600 text-white",
                                            "px-3 py-1 rounded-full text-xs font-bold bg-gray-100 text-gray-600 hover:bg-gray-200",
                                        ),
                                    ),
                                ),
                                class_name="flex flex-wrap gap-2 mb-4",
                            ),
                            rx.el.label(
                                "Custom Tags (up to 6)",
                                class_name="block text-sm font-semibold text-gray-700 mb-2",
                            ),
                            rx.el.div(
                                rx.foreach(
                                    BugState.custom_tags,
                                    lambda t: rx.el.button(
                                        t["name"],
                                        type="button",
                                        on_click=lambda: BugState.toggle_tag_selection(
                                            t["id"]
                                        ),
                                        class_name=rx.cond(
                                            BugState.selected_tag_ids.contains(t["id"]),
                                            "px-3 py-1 rounded-full text-xs font-bold bg-indigo-600 text-white",
                                            "px-3 py-1 rounded-full text-xs font-bold bg-gray-100 text-gray-600 hover:bg-gray-200",
                                        ),
                                    ),
                                ),
                                class_name="flex flex-wrap gap-2 mb-3",
                            ),
                            rx.el.div(
                                rx.el.input(
                                    placeholder="New custom tag...",
                                    name="new_tag_name",
                                    class_name="flex-1 px-3 py-1 text-sm border border-gray-300 rounded-lg outline-none",
                                    key=BugState.new_tag_name,
                                    default_value=BugState.new_tag_name,
                                ),
                                rx.el.button(
                                    "Add Custom Tag",
                                    type="button",
                                    on_click=BugState.add_new_tag,
                                    class_name="px-3 py-1 text-xs font-bold text-white bg-indigo-600 rounded-lg",
                                ),
                                class_name="flex gap-2",
                            ),
                            class_name="mb-6",
                        ),
                        rx.el.div(
                            rx.el.button(
                                "Cancel",
                                type="button",
                                on_click=BugState.toggle_report_form,
                                class_name="px-4 py-2 text-sm font-semibold text-gray-600 hover:bg-gray-100 rounded-lg transition-colors",
                            ),
                            rx.el.button(
                                "Submit Report",
                                type="submit",
                                class_name="px-6 py-2 text-sm font-semibold text-white bg-indigo-600 hover:bg-indigo-700 rounded-lg shadow-sm transition-all",
                            ),
                            class_name="flex justify-end gap-3 pt-4 border-t border-gray-100",
                        ),
                        on_submit=BugState.handle_submit,
                        reset_on_submit=True,
                    ),
                    class_name="bg-white p-8 rounded-2xl shadow-2xl w-full max-w-xl relative",
                ),
                class_name="fixed inset-0 z-50 flex items-center justify-center p-4 bg-gray-900/60 backdrop-blur-sm",
            )
        ),
        class_name=rx.cond(BugState.show_report_form, "block", "hidden"),
    )