#!/bin/bash

exec > /tmp/rofi-color.log 2>&1
set -x

options="default\ngreen\nblue\nred\norange\npink\ncustom_hacker\ncustom_fire\ncustom_sakura\ncustom_neon\ncustom_pastel\ncustom_white\ncustom_cosmos\ncustom_retro"

choice=$(echo -e "$options" | rofi -dmenu -p "color")

if [ -n "$choice" ]; then
    python ~/projects/colors/main.py -p "$choice" -s
fi
