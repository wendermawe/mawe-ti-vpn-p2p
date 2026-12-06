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

# 2. Replace frontend SVG logos (FIXED: netbird-full-light.svg = LIGHT bg, netbird-full.svg = DARK bg)
logos_dir = os.path.join(ui, "frontend", "src", "assets", "logos")
shutil.copyfile("branding/mawe-full-light.svg", os.path.join(logos_dir, "netbird-full-light.svg"))
shutil.copyfile("branding/mawe-full-dark.svg", os.path.join(logos_dir, "netbird-full.svg"))
shutil.copyfile("branding/mawe-icon.svg", os.path.join(logos_dir, "netbird.svg"))
# Increase main logo display height (~1.7x bigger above connect button)
for tsx in glob.glob(os.path.join(ui, "frontend", "src", "**", "*.tsx"), recursive=True):
    with open(tsx, "r", encoding="utf-8") as f:
        t = f.read()
    if "netbird-full" in t:
        t2 = re.sub(r'\bh-(?:7|8|9|10)\b', 'h-14', t)
        t2 = re.sub(r'\bw-(?:28|32|36|40)\b', 'w-56', t2)
        if t2 != t:
            with open(tsx, "w", encoding="utf-8") as f:
                f.write(t2)
            print("ENLARGED_LOGO_IN:", os.path.relpath(tsx, ui))
print("LOGOS_PATCHED_OK")

# 3. Replace ALL system tray & menu PNG icons + Windows icon.ico + appicon.png
assets_dir = os.path.join(ui, "assets")
replaced_pngs = 0
for p in glob.glob(os.path.join(assets_dir, "*.png")):
    base = os.path.basename(p)
    if base.startswith("netbird-menu-dot-"):
        continue  # keep green/red/gray status dots
    shutil.copyfile("branding/icone-mawe-ti-vpn-p2p.png", p)
    replaced_pngs += 1
print(f"REPLACED_TRAY_PNGS={replaced_pngs}")

for p in glob.glob(os.path.join(ui, "build", "windows", "*.ico")):
    shutil.copyfile("branding/icone-mawe-ti-vpn-p2p.ico", p)
    print("REPLACED_WIN_ICO:", p)

appicon = os.path.join(ui, "build", "appicon.png")
if os.path.exists(appicon):
    shutil.copyfile("branding/icone-mawe-ti-vpn-p2p.png", appicon)

info_json = os.path.join(ui, "build", "windows", "info.json")
if os.path.exists(info_json):
    with open(info_json, "r", encoding="utf-8") as f:
        txt = f.read()
    txt = txt.replace("NetBird", "MAWE TI VPN P2P")
    with open(info_json, "w", encoding="utf-8") as f:
        f.write(txt)
    print("PATCHED_INFO_JSON_OK")

# 4. Brand Portuguese (pt) translations
pt_dir = os.path.join(ui, "i18n", "locales", "pt")
for p in glob.glob(os.path.join(pt_dir, "**", "*.json"), recursive=True):
    with open(p, "r", encoding="utf-8") as f:
        txt = f.read()
    txt = txt.replace("NetBird Cloud", "Nuvem MAWE TI").replace("NetBird", "MAWE TI VPN P2P")
    with open(p, "w", encoding="utf-8") as f:
        f.write(txt)
print("I18N_PT_PATCHED_OK")

# 5. Brand window titles recursively across ALL Go files & frontend index.html
patched_go = 0
for p in glob.glob(os.path.join(ui, "**", "*.go"), recursive=True):
    with open(p, "r", encoding="utf-8") as f:
        txt = f.read()
    new_txt = (
        txt.replace('Title: "NetBird"', 'Title: "MAWE TI VPN P2P"')
           .replace('Title:       "NetBird"', 'Title:       "MAWE TI VPN P2P"')
           .replace('Name: "NetBird"', 'Name: "MAWE TI VPN P2P"')
           .replace('Name:        "NetBird"', 'Name:        "MAWE TI VPN P2P"')
           .replace('SetTooltip("NetBird")', 'SetTooltip("MAWE TI VPN P2P")')
    )
    if new_txt != txt:
        with open(p, "w", encoding="utf-8") as f:
            f.write(new_txt)
        patched_go += 1
        print("PATCHED_GO:", os.path.relpath(p, ui))

idx_html = os.path.join(ui, "frontend", "index.html")
if os.path.exists(idx_html):
    with open(idx_html, "r", encoding="utf-8") as f:
        txt = f.read()
    txt = txt.replace("<title>NetBird</title>", "<title>MAWE TI VPN P2P</title>")
    with open(idx_html, "w", encoding="utf-8") as f:
        f.write(txt)

# 6. Default theme to Dark Mode in preferences/store.go (if ThemeSystem default is present)
pref_store = os.path.join(ui, "preferences", "store.go")
if os.path.exists(pref_store):
    with open(pref_store, "r", encoding="utf-8") as f:
        txt = f.read()
    new_txt = txt.replace('Theme: "system"', 'Theme: "dark"').replace('Theme:       "system"', 'Theme:       "dark"')
    if new_txt != txt:
        with open(pref_store, "w", encoding="utf-8") as f:
            f.write(new_txt)
        print("DEFAULT_THEME_DARK_OK")
