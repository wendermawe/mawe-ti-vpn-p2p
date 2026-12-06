import os, glob, shutil, re

nb = "netbird-src"
ui = os.path.join(nb, "client", "ui")

# 1. Replace orange brand palette with MAWE TI Crimson (#d9364e) in globals.css
css_path = os.path.join(ui, "frontend", "src", "globals.css")
with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

replacements = {
    "--color-netbird-50: #fff6ed;": "--color-netbird-50: #fef2f4;",
    "--color-netbird-100: #feecd6;": "--color-netbird-100: #fde6ea;",
    "--color-netbird-150: #ffdfb8;": "--color-netbird-150: #fbd0d8;",
    "--color-netbird-200: #ffd4a6;": "--color-netbird-200: #f8b4c0;",
    "--color-netbird-300: #fab677;": "--color-netbird-300: #f2889b;",
    "--color-netbird-400: #f68330;": "--color-netbird-400: #e55268;",
    "--color-netbird-500: #f46d1b;": "--color-netbird-500: #d9364e;",
    "--color-netbird-600: #e55311;": "--color-netbird-600: #b12338;",
    "--color-netbird-700: #be3e10;": "--color-netbird-700: #991b2e;",
    "--color-netbird-800: #973215;": "--color-netbird-800: #7f1d2d;",
    "--color-netbird-900: #7a2b14;": "--color-netbird-900: #661724;",
    "--color-netbird-950: #421308;": "--color-netbird-950: #3d0c15;",
    "--color-netbird: #f68330;": "--color-netbird: #d9364e;",
    "--color-orange-400: #fb923c;": "--color-orange-400: #e55268;",
    "--color-orange-500: #f97316;": "--color-orange-500: #d9364e;",
    "--color-orange-600: #ea580c;": "--color-orange-600: #b12338;",
}
for k, v in replacements.items():
    css = css.replace(k, v)
with open(css_path, "w", encoding="utf-8") as f:
    f.write(css)
print("CSS_PATCHED_OK")

# 2. Replace frontend SVG logos
logos_dir = os.path.join(ui, "frontend", "src", "assets", "logos")
shutil.copyfile("branding/mawe-full-light.svg", os.path.join(logos_dir, "netbird-full.svg"))
shutil.copyfile("branding/mawe-full-dark.svg", os.path.join(logos_dir, "netbird-full-light.svg"))
shutil.copyfile("branding/mawe-icon.svg", os.path.join(logos_dir, "netbird.svg"))
print("LOGOS_PATCHED_OK")

# 3. Replace Windows/tray icons in client/ui/assets & build/windows
for pattern in [
    os.path.join(ui, "assets", "*.ico"),
    os.path.join(ui, "build", "windows", "*.ico"),
]:
    for p in glob.glob(pattern):
        shutil.copyfile("branding/icone-mawe-ti-vpn-p2p.ico", p)
        print("REPLACED_ICO:", p)

for p in glob.glob(os.path.join(ui, "build", "appicon.png")):
    shutil.copyfile("branding/icone-mawe-ti-vpn-p2p.png", p)
    print("REPLACED_APPICON:", p)

# 4. Brand Portuguese (pt) translations: NetBird -> MAWE TI VPN P2P (preserve URLs/keys)
pt_dir = os.path.join(ui, "i18n", "locales", "pt")
for p in glob.glob(os.path.join(pt_dir, "**", "*.json"), recursive=True):
    with open(p, "r", encoding="utf-8") as f:
        txt = f.read()
    txt = txt.replace("NetBird Cloud", "Nuvem MAWE TI").replace("NetBird", "MAWE TI VPN P2P")
    with open(p, "w", encoding="utf-8") as f:
        f.write(txt)
print("I18N_PT_PATCHED_OK")

# 5. Brand window title in Go files (Title: "NetBird" -> "MAWE TI VPN P2P")
for p in glob.glob(os.path.join(ui, "*.go")):
    with open(p, "r", encoding="utf-8") as f:
        txt = f.read()
    new_txt = txt.replace('Title: "NetBird"', 'Title: "MAWE TI VPN P2P"').replace('Name: "NetBird"', 'Name: "MAWE TI VPN P2P"')
    if new_txt != txt:
        with open(p, "w", encoding="utf-8") as f:
            f.write(new_txt)
        print("PATCHED_GO:", os.path.basename(p))
