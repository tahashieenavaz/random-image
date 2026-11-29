import importlib
import yaml
from functools import cache


@cache
def image_urls(category: str):
    with (
        importlib.resources.files("random_image")
        .joinpath(f"repository/{category}.yaml")
        .open() as stream
    ):
        image_urls = yaml.safe_load(stream=stream)
        return image_urls
