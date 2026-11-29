from functools import cache
from .repository_path import repository_path


@cache
def list_categories():
    yaml_files_generator = repository_path(glob="*.yaml")
    return list(map(lambda x: x.name.replace(".yaml", ""), yaml_files_generator))
