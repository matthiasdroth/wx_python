import wx


class MyFrame(wx.Frame):
    def __init__(self, parent, title):
        super(MyFrame, self).__init__(parent, title=title, size=(600, 500))
        MyPanel(self)


class MyPanel(wx.Panel):
    def __init__(self, parent):
        super(MyPanel, self).__init__(parent)
        self.toggle_count = 0

        vbox = wx.BoxSizer(wx.VERTICAL)
        self.label = wx.StaticText(self, label="Status: Off | Changes: 0")
        vbox.Add(self.label, 0, wx.EXPAND | wx.ALL, 10)

        self.toggle_btn = wx.ToggleButton(self, label="Turn on")
        vbox.Add(self.toggle_btn, 0, wx.ALL, 10)
        self.toggle_btn.Bind(wx.EVT_TOGGLEBUTTON, self.on_toggle)

        self.reset_btn = wx.Button(self, label="Reset")
        vbox.Add(self.reset_btn, 0, wx.ALL, 10)
        self.reset_btn.Bind(wx.EVT_BUTTON, self.on_reset)
        self.SetSizer(vbox)

    def on_toggle(self, event):
        self.toggle_count += 1
        self.update_display()

    def on_reset(self, event):
        self.toggle_count = 0
        self.toggle_btn.SetValue(False)
        self.update_display()

    def update_display(self):
        is_on = self.toggle_btn.GetValue()
        state = "On" if is_on else "Off"
        action = "Turn off" if is_on else "Turn on"
        self.label.SetLabel(f"Status: {state} | Changes: {self.toggle_count}")
        self.toggle_btn.SetLabel(action)


class MyApp(wx.App):
    def OnInit(self):
        self.frame = MyFrame(None, "Toggle Counter with Reset")
        self.frame.Show()
        return True


app = MyApp()
app.MainLoop()
