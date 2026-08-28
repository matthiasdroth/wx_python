import wx
class MyFrame(wx.Frame):
    def __init__(self, parent, title):
        super(MyFrame, self).__init__(parent, title=title, size=(600, 500))
        self.panel = MyPanel(self)

class MyPanel(wx.Panel):
    def __init__(self, parent):
        super(MyPanel, self).__init__(parent)
        vboxsizer = wx.BoxSizer(wx.VERTICAL)
        hboxsizer = wx.BoxSizer(wx.HORIZONTAL)
        
        self.label0 = wx.StaticText(self, label="Label number 0", style=wx.ALIGN_CENTER)
        vboxsizer.Add(self.label0, 0, wx.EXPAND)

        self.label1 = wx.StaticText(self, label="Label number 1", style=wx.ALIGN_CENTER)
        vboxsizer.Add(self.label1, 0, wx.EXPAND)

        self.label2 = wx.StaticText(self, label="Label number 2", style=wx.ALIGN_CENTER)
        hboxsizer.Add(self.label2, 0, wx.EXPAND)

        self.label3 = wx.StaticText(self, label="Label number 3", style=wx.ALIGN_CENTER)
        hboxsizer.Add(self.label3, 0, wx.EXPAND, wx.ALIGN_RIGHT, 20)
        vboxsizer.Add(hboxsizer, 1, wx.ALL|wx.EXPAND)

        self.SetSizer(vboxsizer)

class MyApp(wx.App):
    def OnInit(self):
        self.frame = MyFrame(parent=None, title="Our First Panel")
        self.frame.Show()
        return True

app = MyApp()
app.MainLoop()
