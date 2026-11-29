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
    download_extension: str = "jpg",
    mode: str = "rgb",
    channel_first: bool = True,
):
    category = process_category(category)
    mode = process_mode(mode)
    image_url = random_image_url(category)
    response = requests.get(image_url)
    response.raise_for_status()
    pil = Image.open(BytesIO(response.content)).resize((width, height)).convert(mode)

    if download:
        download_extension = download_extension.lower()
        if download_extension not in {"jpg", "png"}:
            raise Exception("Please use jpg or png extension to download images.")

        import uuid

        filename = str(uuid.uuid4()) + "." + download_extension
        pil.save(filename)

    if as_numpy:
        import numpy

        if channel_first:
            return numpy.asarray(pil).transpose(2, 0, 1)

        return numpy.asarray(pil)

    if as_tensor:
        import numpy
        import torch

        tensor_image = torch.from_numpy(numpy.array(pil))

        if channel_first:
            return tensor_image.permute(2, 0, 1)

        return tensor_image

    return pil
