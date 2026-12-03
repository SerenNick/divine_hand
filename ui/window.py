import wx
from win32ui import CreateStatusBar

# from core.selector import get_selected_files, copy_to_clipboard
from core.methods import *


RGB = {'g' : (200, 255, 200), # light green
       'dg': (125, 250, 125), # green
       'y' : (255, 255, 150), # yellow
       'o' : (255, 200,  50), # orange
       'r' : (255, 175, 175), # red
       'b' : (161, 219, 240)  # blue
       }

class Window(wx.Frame):
    def __init__(self):
        super().__init__(None, title='Divine hand', size=(500, 400))
        self.init_ui()
        self.Centre()

    def init_ui(self):
        panel = wx.Panel(self)
        sizer = wx.BoxSizer(wx.VERTICAL)
        panel.SetSizer(sizer)

        self.btn_copy = wx.Button(panel, label='copy')
        self.outputs = wx.ListBox(panel, style=wx.LB_SINGLE)
        sizer.Add(self.btn_copy, 0, wx.ALL | wx.EXPAND, 5)
        sizer.Add(self.outputs, 1, wx.LEFT | wx.RIGHT | wx.BOTTOM | wx.EXPAND, 5)

        self.sb = self.CreateStatusBar()
        self.sb.SetStatusText('В ожидании чуда')

        self.btn_copy.Bind(wx.EVT_BUTTON, self.on_copy)

    def on_copy(self, event):
        try:
            items = get_selected_files()
        except Exception as e:
            self.set_sb('r', f'{e}')
            return

        if not items:
            self.outputs.Clear()
            self.set_sb('y', 'ничего не выбрано')
            return

        text = to_clipboard(items)
        if wx.TheClipboard.Open():
            wx.TheClipboard.SetData(wx.TextDataObject(text))
            wx.TheClipboard.Close()
        else:
            self.set_sb('r', 'не удалось открыть буфер обмена')
            return

        self.outputs.Clear()
        for item in items:
            self.outputs.Append(item.name)

        self.set_sb('g', f'Скопировано: {len(items)}')

    def set_sb(self, color, msg):
        if not color:
            self.sb.SetBackgroundColour(wx.NullColour)
        else:
            self.sb.SetBackgroundColour(wx.Colour(RGB[color]))
        if msg:
            self.sb.SetStatusText(msg)
        self.sb.Refresh()