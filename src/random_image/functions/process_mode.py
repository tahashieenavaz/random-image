def process_mode(mode: str):
    mode = mode.lower()

    if mode not in {"gray", "grayscale", "cmyk", "hsv", "rgb", "rgba"}:
        raise Exception(f"Invalid image mode was passed: {mode}")

    if mode == "gray":
        return "L"

    if mode == "grayalpha":
        return "LA"

    return mode.upper()
