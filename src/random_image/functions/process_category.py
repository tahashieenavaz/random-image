import random
from typing import Optional
from .list_categories import list_categories


def process_category(category: Optional[str] = None):
    if category is not None:
        if category not in list_categories():
            raise Exception(
                f"Requested category ({category}) is not yet support. You can request it using issues or consider contribution to the project. "
            )
        return category
    return random.choice(list_categories())
