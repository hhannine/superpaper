#!/usr/bin/env python3
"""
Superpaper is a cross-platform multi monitor wallpaper manager.

Written by Henri Hänninen.
"""

#__all__ to be set at some point. Defines the APIs of the module(s).
__author__ = "Henri Hänninen"

import sys
import os
import wx

# Wayland try fix: relaunch under X11 if needed
if os.environ.get("XDG_SESSION_TYPE") == "wayland" and os.environ.get("GDK_BACKEND") != "x11":
    class RelaunchNotice(wx.Frame):
        def __init__(self):
            super().__init__(
                None,
                title="",
                style=wx.STAY_ON_TOP | wx.NO_BORDER | wx.FRAME_SHAPED
            )

            self.SetBackgroundColour(wx.Colour(240, 240, 240))  # light gray background

            panel = wx.Panel(self)
            label = wx.StaticText(
                panel,
                label="Restarting Superpaper with X11 backend\nfor system tray support on Wayland..."
            )

            font = label.GetFont()
            font.PointSize += 2
            label.SetFont(font)

            sizer = wx.BoxSizer(wx.VERTICAL)
            sizer.AddStretchSpacer(1)
            sizer.Add(label, 0, wx.ALIGN_CENTER | wx.ALL, 20)
            sizer.AddStretchSpacer(1)
            panel.SetSizer(sizer)

            self.SetSize((520, 140))
            self.Centre()
            self.Show()
            wx.CallLater(2000, self.relaunch)

        def relaunch(self):
            self.Destroy()
            new_env = {**os.environ, "GDK_BACKEND": "x11"}
            os.execvpe(sys.executable, [sys.executable, "-m", "superpaper"], new_env)


    app = wx.App()
    RelaunchNotice()
    app.MainLoop()


from superpaper.cli import cli_logic
from superpaper.tray import tray_loop
from superpaper.spanmode import set_spanmode

def main():
    """Runs tray applet if no command line arguments are passed, CLI parsing otherwise."""
    set_spanmode()
    if len(sys.argv) <= 1:
        tray_loop()
    else:
        cli_logic()


if __name__ == "__main__":
    main()