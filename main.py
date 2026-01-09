import subprocess
import sys
import argparse
import time

def restart(name):
    restartargs = []
    if len(name.split()) > 1:
        restartargs = name.split()[1::]
        name = name.split()[0]
    subprocess.run(["killall", name])
    subprocess.Popen([name] + restartargs)

def recolor(path):
    r = {
        "__COLOR0__": preset[0],
        "__COLOR1__": preset[1],
        "__COLOR2__": preset[2],
        "__COLOR3__": preset[3],
        "__COLOR4__": preset[4],
        "__COLOR5__": preset[5],
    }

    with open(path + ending, "r") as f:
        file = f.read()
    for c in r:
        file = file.replace(c, r[c])
    with open(path, "w") as f:
        # print(file)
        # print(path)
        f.write(file)

def mix(hex1, hex2, t):
    h1 = hex1.lstrip('#')
    h2 = hex2.lstrip('#')
    r1, g1, b1 = int(h1[0:2], 16), int(h1[2:4], 16), int(h1[4:6], 16)
    r2, g2, b2 = int(h2[0:2], 16), int(h2[2:4], 16), int(h2[4:6], 16)

    r = round(r1 * (1 - t) + r2 * t)
    g = round(g1 * (1 - t) + g2 * t)
    b = round(b1 * (1 - t) + b2 * t)

    return f"#{r:02X}{g:02X}{b:02X}"

#catppuccin mocha
colors = {
    "yellow":      "#f9e2af",
    "peach":       "#fab387",
    "mauve":       "#cba6f7",
    "maroon":      "#eba0ac",
    "blue":        "#89b4fa",
    "base":        "#1e1e2e",
    "sky":         "#89dceb",
    "teal":        "#94e2d5",
    "sapphire":    "#74c7ec",
    "red":         "#f38ba8",
    "mantle":      "#181825",
    "pink":        "#f5c2e7",
    "lavender":    "#b4befe",
    "rosewater":   "#f5e0dc",
    "green":       "#a6e3a1",
    "flamingo":    "#f2cdcd",
    "crust":       "#11111b",
    "surface0":    "#313244",
    "surface1":    "#45475a",
}

home = "/home/kooller"
conf = f"{home}/.config"

presets = {
    "default":  [colors["base"],    colors["mauve"],   colors["lavender"], colors["blue"],      colors["surface0"], colors["surface0"]],
    "green":    [colors["base"],    colors["green"],   colors["teal"],     colors["sapphire"],  colors["surface0"], colors["surface0"]],
    "blue":     [colors["base"],    colors["blue"],    colors["sapphire"], colors["sky"],       colors["surface0"], colors["surface0"]],
    "red":      [colors["base"],    colors["red"],     colors["pink"],     colors["maroon"],    colors["surface0"], colors["surface0"]],
    "orange":   [colors["base"],    colors["peach"],   colors["yellow"],   colors["rosewater"], colors["surface0"], colors["surface0"]],
    "pink":     [colors["base"],    colors["pink"],    colors["mauve"],    colors["lavender"],  colors["surface0"], colors["surface0"]],

    "custom_hacker":    [colors["crust"],   "#4CAF50",  "#81C784",  "#388E3C",  colors["surface0"], colors["surface0"]],
    "custom_fire":      [colors["crust"],   "#ff5722",  "#ff9800",  "#f44336",  colors["surface0"], colors["surface0"]],
    "custom_sakura":    [colors["crust"],   "#e91e63",  "#f48fb1",  "#ad1457",  colors["surface0"], colors["surface0"]],
    "custom_neon":      [colors["crust"],   "#00bcd4",  "#2196f3",  "#2979ff",  colors["surface0"], colors["surface0"]],
    "custom_pastel":    [colors["crust"],   "#ffb74d",  "#ffe082",  "#f57c00",  colors["surface0"], colors["surface0"]],
    "custom_white":     [colors["crust"],   "#ffffff",  "#cccccc",  "#888888",  colors["surface0"], colors["surface0"]],
    "custom_cosmos":    [colors["crust"],   "#9c27b0",  "#673ab7",  "#3f51b5",  colors["surface0"], colors["surface0"]],
    "custom_retro":     [colors["crust"],   "#795548",  "#a1887f",  "#d7ccc8",  colors["surface0"], colors["surface0"]]
}

for i in presets:
    mixed = mix(presets[i][0], presets[i][1], 0.2)
    presets[i][4] = mixed
    mixed = mix(presets[i][0], presets[i][2], 0.2)
    presets[i][5] = mixed

ending = ".template"

#название: [путь бинарник цвет]
configs = {
    "waybar": [f"{conf}/waybar/style.css", "waybar", "#hex"],
    "hyprland": [f"{conf}/hypr/modules/look.conf", None, "hex"],
    "starship": [f"{conf}/starship/starship.toml", None, "#hex"],
    "cava": [f"{conf}/cava/config", None, "#hex"],
    "rofi": [f"{conf}/rofi/config.rasi", None, "#hex"],
    "fastfetch": [f"{conf}/fastfetch/config.jsonc", None, "#hex"],
    "newPage": [f"{home}/projects/newPageInteractive/colors.js", None, "#hex"],
    "term": [f"{home}/projects/term/config.py", None, "#hex"],
    # "swaync": [f"{conf}/swaync/style.css", None, "#hex"],
    "noti": [f"{conf}/noti/config.toml", "/home/kooller/.cargo/bin/noti run", "#hex"],
    "matrix": [f"{home}/projects/term/matrix/matrix.conf", None, "#hex"],
    "kitty": [f"{conf}/kitty/theme.conf", None, "#hex"],
    "nvim": [f"{conf}/nvim/lua/kooller/lazy/colorscheme.lua", None, "#hex"],
    "prism": [f"{home}/.local/share/PrismLauncher/themes/mauve/theme.json", None, "#hex"],
    # "stormy": [f"{conf}/stormy/stormy.toml", None, "#hex"],
}


# if len(sys.argv) > 1:
#     preset = presets[sys.argv[1]]
parser = argparse.ArgumentParser(description="desc")
parser.add_argument("-p", "--preset", type=str, default="default", help="preset", metavar="default")
parser.add_argument("-s", "--showcase", action="store_true", help="ws16 showcase")

args = parser.parse_args()

preset = presets[args.preset]


# preset = ["#111111", "#2a2a2a", "#444444", "#777777", "#aaaaaa", "#dddddd"]

preset[0] = colors["crust"]
# preset = ["#111111", "#555555", "#777777", "#aaaaaa", "#cccccc", "#f0f0f0"]

print(preset)

presetCopy = preset.copy()

def changeFormat(f):
    match (f):
        case "#hex":
            for i in range(len(preset)):
                preset[i] = presetCopy[i]
        case "hex":
            for i in range(len(preset)):
                preset[i] = presetCopy[i].replace("#", "")

#hyprpaper
subprocess.run(["./wallpaper.sh", preset[0], preset[1], preset[2], "0.5"], cwd=f"{home}/Pictures/arch")
subprocess.run(["/bin/python", "cat-bg.py", preset[0], preset[1], preset[2], "1.0"], cwd=f"{home}/Pictures")

#newPage
subprocess.run(["/bin/python", "edge.py", preset[0]], cwd=f"{home}/projects/newPageInteractive")

#fastfetch logo
# magick ~/Pictures/arch/arch-gradient.png -type TrueColorMatte -depth 8 ~/Pictures/arch/arch-logo.png
subprocess.run(["magick", f"{home}/Pictures/arch/arch-gradient.png", "-type", "TrueColorMatte", "-depth", "8", f"{home}/Pictures/arch/arch-logo.png"], check=True)

#hyprpaper
subprocess.run(["/bin/python", f"{home}/Pictures/iusearchbtw.py", preset[0], "70", "120", preset[1], preset[2], "-45"])
restart("hyprpaper")

#конфиги
for config in configs:
    print(f"\n[{config}]\n")
    changeFormat(configs[config][2])
    recolor(configs[config][0])
    if configs[config][1] != None:
        restart(configs[config][1])

time.sleep(1)

if args.showcase:
    subprocess.Popen([f"{home}/projects/colors/test.sh"])
