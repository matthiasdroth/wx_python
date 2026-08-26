import wx 
 
app = wx.App() 
window = wx.Frame(None, title = "Meine erste wxPython-App", size = (400,250)) 
panel = wx.Panel(window) 
label = wx.StaticText(panel, label="Matthias", pos = (100,50)) 
window.Show(True) 
app.MainLoop()
