import random
import importlib
import yaml
import requests
from typing import Optional
from functools import cache
from io import BytesIO
from PIL import Image


@cache
def repository_path(glob: Optional[str] = None):
    base_path = importlib.resources.files("random_image").joinpath(f"repository")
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


@cache
def image_urls(category: str):
    with (
        importlib.resources.files("random_image")
        .joinpath(f"repository/{category}.yaml")
        .open() as stream
    ):
        image_urls = yaml.safe_load(stream=stream)
        return image_urls


def random_image_url(category: str):
    return random.choice(image_urls(category))


def random_image(
    category: Optional[str] = None, as_numpy: bool = False, as_tensor: bool = False
):
    category = process_category(category)
    image_url = random_image_url(category)
    response = requests.get(image_url)
    response.raise_for_status()
    pil = Image.open(BytesIO(response.content))

    if as_numpy:
        import numpy

        return numpy.asarray(pil)

    if as_tensor:
        import torch

        return torch.from_numpy(numpy.asarray(pil))

    return pil
