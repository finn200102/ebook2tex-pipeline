import os
import shutil

import yaml
from jinja2 import Environment, FileSystemLoader


def create_book():
    """
    Create a book from a chapters folder using book.yaml config.
    """
    config_path = "book.yaml"
    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    project_folder = config.get("path")
    title = config.get("title")
    author = config.get("author")
    date = config.get("date", "")
    series = config.get("series", "")
    number = config.get("number", 1)

    env = Environment(
        loader=FileSystemLoader("."),
        block_start_string="((*",
        block_end_string="*))",
        variable_start_string="(((",
        variable_end_string=")))",
        comment_start_string="((=",
        comment_end_string="=))",
    )

    with open("book_template.tex", "r") as f:
        template_str = f.read()

    template = env.from_string(template_str)

    chapters_dir = os.path.join(project_folder, "chapters")
    chapters_list = [
        f"chapters/{j + 1:04d}-split.tex" for j in range(len(os.listdir(chapters_dir)))
    ]

    rendered = template.render(
        title=title,
        author=author,
        date=date,
        series=series,
        number=number,
        chapters=chapters_list,
    )

    with open(f"{project_folder}/{title}.tex", "w", encoding="utf-8") as f:
        f.write(rendered)

    with open(f"{project_folder}/.latexmkrc", "w", encoding="utf-8") as f:
        f.write("$out_dir = 'build';\n$aux_dir = 'build';")

    dest_part = os.path.join(project_folder, "parts")
    if os.path.exists("parts") and not os.path.exists(dest_part):
        shutil.copytree("parts", dest_part)

    dest_preamble = os.path.join(project_folder, "preamble.tex")
    if os.path.exists("preamble.tex") and not os.path.exists(dest_preamble):
        shutil.copy2("preamble.tex", dest_preamble)


if __name__ == "__main__":
    create_book()
