import random
from .image_urls import image_urls


def random_image_url(category: str):
    return random.choice(image_urls(category))
