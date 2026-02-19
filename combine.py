import os

from jinja2 import Environment, FileSystemLoader


def create_book(
    title: str,
    author: str,
    date: str,
    project_folder: str,
    use_title: bool = False,
):
    """
    Create a book from a chapters folder.
    """
    env = Environment(
        loader=FileSystemLoader("."),
        block_start_string="((*",
        block_end_string="*))",
        variable_start_string="(((",
        variable_end_string=")))",
        comment_start_string="((=",
        comment_end_string="=))",
    )

    # Usage
    last_chapter_number = 0
    with open("book_template.tex", "r") as f:
        template_str = f.read()

    template = env.from_string(template_str)

    chapters_list = [
        f"{project_folder}/chapters/{j + 1:04d}-split.tex"
        for j in range(len(os.listdir(project_folder + "/chapters")))
    ]
    # Render with your data
    rendered = template.render(
        title=title,
        author=author,
        date=date,  # or specific date
        chapters=chapters_list,
    )

    # Write to file
    with open(f"{project_folder}/{title}.tex", "w", encoding="utf-8") as f:
        f.write(rendered)

    with open(f"{project_folder}/.latexmkrc", "w", encoding="utf-8") as f:
        text = "$out_dir = 'build';\n$aux_dir = 'build';"
        f.write(text)


if __name__ == "__main__":
    folderpath = "/Users/finng/Home/Programmieren/Projects/ebook2tex-pipeline/books/the-wheel-of-time/the-eye-of-the-world"
    project_folder = folderpath
    title = "The Eye of the World"
    author = "Robert Jordan"
    date = "January 15, 1990"
    number = 1
    series = "The Wheel of Time"
    epub_path = folderpath + "/the-eye-of-the-world.epub"

    create_book(title, author, date, project_folder)
