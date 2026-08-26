"""Verify that this project is ready for wxPython development."""

import platform
import sys

import wx


print(f"Python:   {sys.version.split()[0]}")
print(f"Machine:  {platform.machine()}")
print(f"wxPython: {wx.version()}")
