"""Generates LaTeX commands for numbers from text files."""

import tomllib
from pathlib import Path

with open("./config.toml", "rb") as f:
    config = tomllib.load(f)

SOURCE_FOLDER = Path(config["directories"]["statistics_dir"])


if __name__ == '__main__':
    out_path = SOURCE_FOLDER / 'numbers.tex'
    with out_path.open('w', encoding='utf-8') as out:
        for input_path in sorted(SOURCE_FOLDER.glob('*.txt')):
            number_value = input_path.read_text(encoding='utf-8').strip()
            name_l = input_path.stem.split('_')
            number_name = name_l[0] + "".join(map(str.capitalize, name_l[1:]))
            out.write(f"\\newcommand{{\\{number_name}}}{{{number_value}}}\n")
