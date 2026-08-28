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

        self.toggleBtn = wx.ToggleButton(self, label="Click me to turn on")
        vbox.Add(self.toggleBtn, 0)
        self.toggleBtn.Bind(wx.EVT_TOGGLEBUTTON, self.OnToggleClick)

        self.SetSizer(vbox)

    def OnToggleClick(self, event):
        is_on = event.IsChecked()
        button = event.GetEventObject()

        if is_on:
            self.label.SetLabel("On")
            button.SetLabel("Click to turn off")
        else:
            self.label.SetLabel("Off")
            button.SetLabel("Click to turn on")


class MyApp(wx.App):
    def OnInit(self):
        self.frame = MyFrame(parent=None, title="Toggle-Beispiel")
        self.frame.Show()
        return True


app = MyApp()
app.MainLoop()
