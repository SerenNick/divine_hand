import wx
from ui.window import Window

def main():
    app = wx.App(False)
    frame = Window()
    frame.Show()
    app.MainLoop()

if __name__ == "__main__":
    main()
