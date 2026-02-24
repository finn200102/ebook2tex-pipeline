import os
import subprocess
import glob
import re

import yaml


def similarity(s1, s2):
    s1, s2 = s1.lower().strip(), s2.lower().strip()
    if s1 == s2:
        return 1.0
    if not s1 or not s2:
        return 0.0
    matching = sum(1 for a, b in zip(s1, s2) if a == b)
    return matching / max(len(s1), len(s2))


def clean_duplicate_title(tex_file, chapter_title):
    with open(tex_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    if len(lines) < 2:
        return

    for i, line in enumerate(lines):
        if line.strip().startswith("\\chapter{"):
            for j in range(i + 1, min(i + 6, len(lines))):
                check_line = lines[j].strip()
                if not check_line:
                    continue
                if similarity(check_line, chapter_title) >= 0.9:
                    lines[j] = ""
                    break
            break

    with open(tex_file, "w", encoding="utf-8") as f:
        f.writelines(lines)


def split_book():
    config_path = "book.yaml"
    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    project_folder = config.get("path")
    epub_path = os.path.join(project_folder, "book.epub")
    chapters_dir = os.path.join(project_folder, "chapters")

    os.makedirs(chapters_dir, exist_ok=True)

    print("Step 1: Splitting EPUB into chapters...")
    subprocess.run(
        [
            "calibre-debug",
            "--run-plugin",
            "EpubSplit",
            "--",
            "--output-dir",
            chapters_dir,
            "--split-by-section",
            epub_path,
        ],
        check=True,
    )

    print("Converting each chapter EPUB to text...")
    epub_files = sorted(glob.glob(os.path.join(chapters_dir, "*.epub")))
    for epub_file in epub_files:
        txt_file = os.path.splitext(epub_file)[0] + ".txt"
        subprocess.run(
            ["ebook-convert", epub_file, txt_file],
            check=True,
        )

    print("Creating LaTeX chapter files...")
    for epub_file in epub_files:
        base = os.path.splitext(os.path.basename(epub_file))[0]
        txt_file = os.path.join(chapters_dir, base + ".txt")
        tex_file = os.path.join(chapters_dir, base + ".tex")

        title = get_title(epub_file) or base

        with open(txt_file, "r", encoding="utf-8") as f:
            content = f.read()

        with open(tex_file, "w", encoding="utf-8") as f:
            f.write(f"\\chapter{{{title}}}\n\n")
            f.write(content)

        clean_duplicate_title(tex_file, title)

    print("Cleaning up intermediate files...")
    for epub_file in epub_files:
        os.remove(epub_file)
        txt_file = os.path.splitext(epub_file)[0] + ".txt"
        os.remove(txt_file)

    print(f"Done! Chapters saved to {chapters_dir}")


def get_title(epub_path):
    result = subprocess.run(
        ["ebook-meta", epub_path],
        capture_output=True,
        text=True,
    )
    for line in result.stdout.splitlines():
        if "Title" in line and ":" in line:
            title = line.split(":", 1)[1].strip()
            return title if title else None
    return None


if __name__ == "__main__":
    split_book()
