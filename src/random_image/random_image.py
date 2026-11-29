import random
import urllib
from typing import Optional
from functools import cache


@cache
def repository_path(glob: Optional[str] = None):
    base_path = urllib.resources.files("random_image").joinpath(f"repository")
    if glob is not None:
        return base_path.glob(glob)
    return base_path


@cache
def list_categories():
    yaml_files_generator = repository_path(glob="*.yaml")
    return list(map(lambda x: x.name.replace(".yaml", ""), yaml_files_generator))


def process_category(category: Optional[str] = None):
    if category is not None:
        return category
    return random.choice(list_categories())


def random_image(category: Optional[str] = None):
    category = process_category(category)
