import requests
from typing import Optional
from io import BytesIO
from PIL import Image
from random_image.functions import random_image_url
from random_image.functions import process_category
from random_image.functions import process_mode


def random_image(
    category: Optional[str] = None,
    as_numpy: bool = False,
    as_tensor: bool = False,
    width: int = 300,
    height: int = 300,
    download: bool = False,
    mode: str = "rgb",
):
    category = process_category(category)
    mode = process_mode(mode)
    image_url = random_image_url(category)
    response = requests.get(image_url)
    response.raise_for_status()
    pil = Image.open(BytesIO(response.content)).resize((width, height)).convert(mode)

    if download:
        import uuid

        filename = str(uuid.uuid4()) + ".jpg"
        with open(filename, "wb") as handler:
            handler.write(response.content)

    if as_numpy:
        import numpy

        return numpy.asarray(pil)

    if as_tensor:
        import numpy
        import torch

        return torch.from_numpy(numpy.asarray(pil))

    return pil
