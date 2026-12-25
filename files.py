from pathlib import Path

colors_path = str(Path.home()) + "/.config/amber-colors"


def set_colors_path(path):
    colors_path = path

def ensure_dir(path=colors_path):
    folder = Path(path)
    folder.mkdir(parents=True, exist_ok=True)

def save_file(name, contents):
    with open(f"{colors_path}/{name}", "w", encoding="utf-8") as f:
        f.seek(0)
        f.write(contents)
