# Superpaper Fork TODO

Just a list to keep track of stuff I’ve already done and stuff I still wanna do.

Done

- Replaced that old folder picker with a multi-image file dialog. I got tired of adding one wallpaper at a time :/
- Made it auto-relaunch under Wayland with `GDK_BACKEND=x11` so the tray icon stops ghosting out.
- Added a splash message before it relaunches so users know what’s up.
- Cleaned up unused onAdd() junk from config dialog.

Working On / Planning

- Speed up launch — it’s still a bit slow. Adding multiple wallpapers makes the app hang for a bit. No big deal, but I want to see
- Get some high-res icons so it stops looking like a 2007 GTK app.
- Add drag-and-drop support for wallpaper images.
- Think about fallback if even `GDK_BACKEND=x11` fails for some setups.
- Maybe bundle this thing as an AppImage or tarball for easy installs? I don't know
- Decide whether to rename the whole project and go solo.

Random Ideas

- Export/import config as JSON or YAML
- Show monitor previews with DPI outlines
- Add some KDE-friendly magic like detecting Plasma wallpaper state
