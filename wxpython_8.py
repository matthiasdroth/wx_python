import wx

class MyFrame(wx.Frame):
    def __init__(self, parent, title):
        super(MyFrame, self).__init__(parent, title=title, size=(600, 500))
        self.panel = MyPanel(self)


class MyPanel(wx.Panel):
    def __init__(self, parent):
        super(MyPanel, self).__init__(parent)
        vbox = wx.BoxSizer(wx.VERTICAL)

        self.label = wx.StaticText(self, label="Hello World")
        vbox.Add(self.label, 0, wx.EXPAND)

        self.toggleBtn = wx.ToggleButton(self, label="Click me to turn on/off")
        vbox.Add(self.toggleBtn, 0)
        self.toggleBtn.Bind(wx.EVT_TOGGLEBUTTON, self.OnToggle)

        self.SetSizer(vbox)

    def OnToggle(self, event):
        state = "on" if event.IsChecked() else "off"
        self.label.SetLabel(f"Toggle is {state}")


class MyApp(wx.App):
    def OnInit(self):
        self.frame = MyFrame(parent=None, title="Toggle-Beispiel")
        self.frame.Show()
        return True

app = MyApp()
app.MainLoop()
