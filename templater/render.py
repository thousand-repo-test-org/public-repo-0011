"""Minimal safe template renderer: {{ var }}, {% if %}, {% for %}."""

import html
import re
from typing import Any

TOKEN_RE = re.compile(r"({{.*?}}|{%.*?%})", re.DOTALL)


class TemplateError(Exception):
    pass


def _lookup(context: dict[str, Any], path: str) -> Any:
    value: Any = context
    for part in path.strip().split("."):
        if isinstance(value, dict):
            value = value.get(part)
        else:
            value = getattr(value, part, None)
        if value is None:
            return None
    return value


def render(template: str, context: dict[str, Any], escape: bool = True) -> str:
    tokens = TOKEN_RE.split(template)
    output: list[str] = []
    skip_depth = 0
    loop_stack: list[tuple[int, str, list[Any], int]] = []
    i = 0
    while i < len(tokens):
        token = tokens[i]
        if token.startswith("{%"):
            directive = token[2:-2].strip()
            if directive.startswith("if "):
                condition = _lookup(context, directive[3:])
                if skip_depth or not condition:
                    skip_depth += 1
            elif directive == "endif":
                if skip_depth:
                    skip_depth -= 1
            elif directive.startswith("for "):
                match = re.fullmatch(r"for (\w+) in ([\w.]+)", directive)
                if not match:
                    raise TemplateError(f"bad for-directive: {directive!r}")
                var, path = match.groups()
                items = _lookup(context, path) or []
                if not items or skip_depth:
                    skip_depth += 1
                    loop_stack.append((i, var, [], 0))
                else:
                    context[var] = items[0]
                    loop_stack.append((i, var, list(items), 0))
            elif directive == "endfor":
                start, var, items, idx = loop_stack[-1]
                if idx + 1 < len(items) and not skip_depth:
                    loop_stack[-1] = (start, var, items, idx + 1)
                    context[var] = items[idx + 1]
                    i = start
                else:
                    if skip_depth:
                        skip_depth -= 1
                    loop_stack.pop()
        elif token.startswith("{{"):
            if not skip_depth:
                value = _lookup(context, token[2:-2])
                text = "" if value is None else str(value)
                output.append(html.escape(text) if escape else text)
        elif not skip_depth:
            output.append(token)
        i += 1
    return "".join(output)
