import reflex as rx


def bbcode_help() -> rx.Component:
    return rx.el.div(
        rx.el.p(
            "Formatting: [b]bold[/b] [i]italic[/i] [u]underline[/u] [s]strike[/s] [code]code[/code] [url=link]text[/url] [quote]quote[/quote] [color=red]colored[/color] [list][*]item[/list]",
            class_name="text-[10px] text-gray-500 mt-2 mb-2 font-mono",
        )
    )