import wx
class MyFrame(wx.Frame):
    def __init__(self, parent, title):
        super(MyFrame, self).__init__(parent, title=title, size=(600, 500))
        self.panel = MyPanel(self)

class MyPanel(wx.Panel):
    def __init__(self, parent):
        super(MyPanel, self).__init__(parent)
        gridSizer = wx.GridSizer(4, 4, 5, 5)
        for i in range(1, 17):
            btn = "Button #"+str(i)
            gridSizer.Add(wx.Button(self, label=btn), 0, wx.EXPAND)
        self.SetSizer(gridSizer)

app = wx.App()
frame = MyFrame(None, "Grid-Beispiel")
frame.Show()
app.MainLoop()
