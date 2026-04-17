from typing import Any, Dict, Optional

from jinja2 import Environment, FileSystemLoader, StrictUndefined


def render_from_file(
    path: str, template: str, jinja_filters: Optional[Dict[str, Any]] = None, **kwargs: Any
) -> str:
    pass


def render_from_string(
    template: str, jinja_filters: Optional[Dict[str, Any]] = None, **kwargs: Any
) -> str:
    pass
