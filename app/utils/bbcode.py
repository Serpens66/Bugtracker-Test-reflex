import html
import re


def parse_bbcode(text: str) -> str:
    if not text:
        return ""
    safe_text = html.escape(text)
    safe_text = re.sub(
        "\\[b\\](.*?)\\[/b\\]",
        "<strong>\\1</strong>",
        safe_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    safe_text = re.sub(
        "\\[i\\](.*?)\\[/i\\]",
        "<em>\\1</em>",
        safe_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    safe_text = re.sub(
        "\\[u\\](.*?)\\[/u\\]",
        '<span style="text-decoration:underline">\\1</span>',
        safe_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    safe_text = re.sub(
        "\\[s\\](.*?)\\[/s\\]",
        '<span style="text-decoration:line-through">\\1</span>',
        safe_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    safe_text = re.sub(
        "\\[code\\](.*?)\\[/code\\]",
        '<code class="bg-gray-100 px-1.5 py-0.5 rounded text-sm font-mono text-red-600">\\1</code>',
        safe_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    safe_text = re.sub(
        "\\[url=(.*?)\\](.*?)\\[/url\\]",
        '<a href="\\1" class="text-indigo-600 underline hover:text-indigo-800" target="_blank" rel="noopener noreferrer">\\2</a>',
        safe_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    safe_text = re.sub(
        "\\[url\\](.*?)\\[/url\\]",
        '<a href="\\1" class="text-indigo-600 underline hover:text-indigo-800" target="_blank" rel="noopener noreferrer">\\1</a>',
        safe_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    safe_text = re.sub(
        "\\[color=(.*?)\\](.*?)\\[/color\\]",
        '<span style="color:\\1">\\2</span>',
        safe_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    safe_text = re.sub(
        "\\[size=(.*?)\\](.*?)\\[/size\\]",
        '<span style="font-size:\\1px">\\2</span>',
        safe_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    safe_text = re.sub(
        "\\[quote=(.*?)\\](.*?)\\[/quote\\]",
        '<blockquote class="border-l-4 border-gray-300 pl-4 py-2 my-2 italic text-gray-600 bg-gray-50 rounded-r-lg"><div class="font-bold text-xs text-gray-500 mb-1">\\1 wrote:</div>\\2</blockquote>',
        safe_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    safe_text = re.sub(
        "\\[quote\\](.*?)\\[/quote\\]",
        '<blockquote class="border-l-4 border-gray-300 pl-4 py-2 my-2 italic text-gray-600 bg-gray-50 rounded-r-lg">\\1</blockquote>',
        safe_text,
        flags=re.DOTALL | re.IGNORECASE,
    )

    def list_replace(match):
        content = match.group(1)
        items = re.split("\\[\\*\\]", content)[1:]
        items_html = "".join(
            (f"<li>{item.strip()}</li>" for item in items if item.strip())
        )
        return f'<ul class="list-disc pl-5 space-y-1">{items_html}</ul>'

    safe_text = re.sub(
        "\\[list\\](.*?)\\[/list\\]",
        list_replace,
        safe_text,
        flags=re.DOTALL | re.IGNORECASE,
    )
    safe_text = safe_text.replace(
        """
""",
        "<br/>",
    )
    return safe_text