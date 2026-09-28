import os

from api import *

output_file = os.path.expanduser("/tmp/colormap-settings.txt")


def ensure_output_file():
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    if not os.path.exists(output_file):
        open(output_file, "a").close()


def format_colormap_settings(filename, colormap):
    """Format colormap settings as a single line"""
    center = colormap.center
    radius = colormap.radius
    return f"{filename},{center[0]},{center[1]},{center[2]},{radius}"


def save_colormap_for_image(filename, colormap):
    """Save colormap settings for an image, replacing existing entry if present"""
    ensure_output_file()

    # Read existing lines
    lines = []
    try:
        with open(output_file, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        pass

    # Remove existing entry for this filename
    lines = [l for l in lines if not l.startswith(filename + ",")]

    # Add new entry
    new_line = format_colormap_settings(filename, colormap) + "\n"
    lines.append(new_line)

    # Write back (use "w" to overwrite, not "a" to append)
    with open(output_file, "w") as f:
        f.writelines(lines)


def load_colormap_for_image(filename, colormap):
    """Load colormap settings for an image from file"""
    ensure_output_file()

    try:
        with open(output_file, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if parts[0] == filename and len(parts) >= 5:
                    print(parts)
                    # parts: [filename, center0, center1, center2, radius]
                    center = (float(parts[1]), float(parts[2]), float(parts[3]))
                    radius = float(parts[4])
                    colormap.center = center
                    colormap.radius = radius
                    return True
    except Exception:
        pass

    return False


def on_tick():
    if is_key_pressed("k"):
        window = get_focused_window()
        if window and window.current_sequence:
            seq = window.current_sequence
            filename = seq.current_filename
            colormap = seq.colormap

            if filename and colormap:
                save_colormap_for_image(filename, colormap)

    if is_key_pressed("j"):
        window = get_focused_window()
        if window and window.current_sequence:
            seq = window.current_sequence
            filename = seq.current_filename
            colormap = seq.colormap

            if filename and colormap:
                load_colormap_for_image(filename, colormap)
