import wx


class MyFrame(wx.Frame):
    def __init__(self, parent, title):
        super(MyFrame, self).__init__(parent, title=title, size=(600, 500))
        self.panel = MyPanel(self)


class MyPanel(wx.Panel):
    def __init__(self, parent):
        super(MyPanel, self).__init__(parent)
        sizer = wx.BoxSizer(wx.HORIZONTAL)
        self.label = wx.StaticText(self, label="Something")
        sizer.Add(self.label, 1, wx.EXPAND)
        self.btn = wx.Button(self, label="Click Me")
        sizer.Add(self.btn, 0)
        self.btn.Bind(wx.EVT_BUTTON, self.X)
        self.SetSizer(sizer)

    def X(self, event):
        self.label.SetLabelText("Hello World")


class MyApp(wx.App):
    def OnInit(self):
        self.frame = MyFrame(parent=None, title="")
        self.frame.Show()
        return True


app = wx.App()
frame = MyFrame(None, "Grid-Beispiel")
frame.Show()
app.MainLoop()
