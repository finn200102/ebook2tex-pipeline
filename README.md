# ebook2tex-pipeline

Convert EPUB ebooks into LaTeX chapter files and compile them into a PDF book.

## Overview

This pipeline takes an EPUB file and converts it into a properly structured LaTeX book with per-chapter files. It consists of two main scripts:

1. **split.py** - Splits an EPUB into individual chapter `.tex` files
2. **combine.py** - Combines chapter files into a full LaTeX book using a template

## Requirements

- Python 3.13+
- [Calibre](https://calibre-ebook.com/) (provides `calibre-debug`, `ebook-convert`, `ebook-meta`)
- A LaTeX distribution (e.g., TeX Live, MacTeX)

## Installation

```bash
# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -e .
```

## Project Structure

```
.
├── book.yaml              # Book configuration
├── book_template.tex      # LaTeX template for the full book
├── split.py               # Split EPUB into chapter .tex files
├── combine.py             # Combine chapters into a LaTeX book
├── preamble.tex          # LaTeX preamble settings
├── parts/                 # Reusable LaTeX parts (chapter titles, ornaments)
├── books/                 # Book files organized by author/series
│   └── author/
│       └── series/
│           └── book/
│               ├── book.epub      # Source EPUB
│               └── chapters/      # Generated chapter .tex files
└── build/                 # LaTeX build output (generated)
```

## Usage

### 1. Configure book.yaml

Edit `book.yaml` with your book details:

```yaml
title: "The Color of Magic"
author: "Terry Pratchett"
date: "December 1, 1983"
series: "Discworld"
number: 1
path: "books/terry-pratchett/discworld/the-color-of-magic"
```

### 2. Place the EPUB

Put your EPUB file at `<path>/book.epub` (e.g., `books/terry-pratchett/discworld/the-color-of-magic/book.epub`)

### 3. Split EPUB into chapters

```bash
python split.py
```

This will:
- Split the EPUB into chapter EPUBs
- Convert each chapter to plain text
- Create `.tex` files with `\chapter{...}` headings

Output: `<path>/chapters/0001-split.tex`, `0002-split.tex`, etc.

### 4. Combine into a LaTeX book

```bash
python combine.py
```

This will:
- Read all chapter `.tex` files from the chapters folder
- Generate a full LaTeX book using `book_template.tex`
- Create `.latexmkrc` for build configuration
- Copy the `parts/` folder to the book directory

Output: `<path>/<title>.tex` (e.g., `The Color of Magic.tex`)

### 5. Compile to PDF

```bash
cd <path>
latexmk -pdf <title>.tex
```

Or manually:
```bash
pdflatex <title>.tex
```

## Workflow Summary

```
book.epub → split.py → chapters/*.tex → combine.py → book.tex → PDF
```

## License

MIT
