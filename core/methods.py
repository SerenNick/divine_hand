import wx
from pathlib import Path
from .models import FileItem

RGB = {'g' : (200, 255, 200), # light green
       'y' : (255, 255, 150), # yellow
       'r' : (255, 175, 175), # red
       }

def get_selected_files() -> list[FileItem]:
    from pywinselect import get_selected
    paths = get_selected(filter_type='files', only_explorer=True)
    return [FileItem.from_path(Path(p)) for p in paths]

def to_clipboard(items: list[FileItem]) -> str:
    return '\n'.join(sorted(item.name for item in items))

def set_sb(sb: wx.StatusBar, color, msg) -> None:
    if not color:
        sb.SetBackgroundColour(wx.NullColour)
    else:
        sb.SetBackgroundColour(wx.Colour(RGB[color]))
    if msg:
        sb.SetStatusText(msg)
    sb.Refresh()
