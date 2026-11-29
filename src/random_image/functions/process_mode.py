def process_mode(mode: str):
    if mode == "gray":
        return "L"

    if mode == "grayalpha":
        return "LA"

    return mode.upper()
