from pathlib import Path
from .models import FileItem

def get_selected_files() -> list[FileItem]:
    from pywinselect import get_selected
    paths = get_selected(filter_type='files', only_explorer=True)
    return [FileItem.from_path(Path(p)) for p in paths]

def to_clipboard(items: list[FileItem]) -> str:
    return '\n'.join(sorted(item.name for item in items))
