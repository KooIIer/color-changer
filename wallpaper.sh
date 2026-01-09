#!/bin/sh

CONFIG="$HOME/.config/hypr/hyprpaper.conf"

choice=$(printf "arch\niusearchbtw\ncat" | rofi -dmenu -p "wp")

case "$choice" in
    "arch")
        cat > "$CONFIG" <<EOF
wallpaper {
    monitor =
    path = ~/Pictures/arch/arch-wallpaper.png
}
splash = false
ipc = true
EOF
        ;;
    "iusearchbtw")
        cat > "$CONFIG" <<EOF
wallpaper {
    monitor =
    path = ~/Pictures/arch/iusearchbtw_big.png
}
splash = false
ipc = true
EOF
        ;;
    "cat")
        cat > "$CONFIG" <<EOF
wallpaper {
    monitor =
    path = ~/Pictures/cat-bg.png
}
splash = false
ipc = true
EOF
        ;;
esac

pkill hyprpaper
hyprpaper &
