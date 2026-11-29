import importlib
from functools import cache
from typing import Optional


@cache
def repository_path(glob: Optional[str] = None):
    base_path = importlib.resources.files("random_image").joinpath(f"repository")
    if glob is not None:
        return base_path.glob(glob)
    return base_path
