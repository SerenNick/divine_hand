from dataclasses import dataclass
from pathlib import Path

@dataclass
class FileItem:
    full_path: Path
    name: str
    extension: str

    @classmethod
    def from_path(cls, path: Path) -> 'FileItem':
        return cls(full_path=path,
                   name=path.stem,
                   extension=path.suffix.lstrip('.'),
                   )
