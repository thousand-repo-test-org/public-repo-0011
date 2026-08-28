"""Load and cache templates from a directory."""

import os

from .render import TemplateError, render


class TemplateLoader:
    def __init__(self, root: str):
        self.root = os.path.abspath(root)
        self._cache: dict[str, str] = {}

    def _read(self, name: str) -> str:
        if name in self._cache:
            return self._cache[name]
        path = os.path.abspath(os.path.join(self.root, name))
        if not path.startswith(self.root + os.sep):
            raise TemplateError(f"template path escapes root: {name!r}")
        with open(path, encoding="utf-8") as f:
            source = f.read()
        self._cache[name] = source
        return source

    def render(self, name: str, context: dict, escape: bool = True) -> str:
        return render(self._read(name), dict(context), escape=escape)
