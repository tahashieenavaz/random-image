# random-image

Load a random image instantly for computer vision artisans.

## Installation

Use `pip`:

```bash
pip install random-image
```

### Installation From Source

```bash
git clone git@github.com:tahashieenavaz/random-image.git
pip install -e .
```

## Configuration

```py
def random_image(
    category: Optional[str] = None,
    as_numpy: bool = False,
    as_tensor: bool = False,
    width: int = 300,
    height: int = 300,
):
```

## Supported Image Classes (Categories)

- car
- dog
- rabbit

## Copyright

The images are all drawn out of free images of [Unsplash.com](https://unsplash.com), needless to say we do not claim the ownership of images.

All other rights are reserved for Taha Shieenavaz.