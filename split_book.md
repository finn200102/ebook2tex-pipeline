
---

````markdown
# 📚 EPUB → LaTeX Chapters Workflow

This guide explains how to split an `.epub` ebook into per–chapter `.tex` files, each beginning with a `\chapter{...}` heading, and optionally combine them into a full LaTeX book.

---

## 🔧 Requirements

- [Calibre](https://calibre-ebook.com/) (provides `calibre-debug`, `ebook-convert`, `ebook-meta`)
- A LaTeX distribution (e.g. TeX Live, MikTeX)
- A Unix-like shell (Linux, macOS, WSL, etc.)

---

## 🚀 Step-by-Step

### 1. Split the EPUB into chapters

```bash
calibre-debug --run-plugin EpubSplit -- --split-by-section --output-dir ./chapters name.epub
````

This creates chapter files such as:

```
chapters/0001-split.epub
chapters/0002-split.epub
...
```

---

### 2. Convert each chapter EPUB to plain text

```bash
for f in chapters/*.epub; do
    ebook-convert "$f" "${f%.epub}.txt"
done
```

This produces:

```
chapters/0001-split.txt
chapters/0002-split.txt
...
```

---

### 3. Wrap text in LaTeX `\chapter{}` and save as `.tex`

Run this loop:

```bash
for f in chapters/*.epub; do
    base=$(basename "$f" .epub)
    txtfile="chapters/$base.txt"
    texfile="chapters/$base.tex"

    # Extract title from EPUB metadata (fallback: filename)
    title=$(ebook-meta "$f" | grep '^Title' | cut -d: -f2- | sed 's/^ *//')
    if [ -z "$title" ]; then
        title="$base"
    fi

    # Create LaTeX chapter file
    {
        echo "\\chapter{$title}"
        echo
        cat "$txtfile"
    } > "$texfile"
done
```

Now you have:

```
chapters/0001-split.tex
chapters/0002-split.tex
...
```

Each file starts with a proper LaTeX `\chapter{}` heading.

```
```
sed -i.bak -E '/^\\chapter\{([^}]*)\}/ {
  N
  :loop
  /\n[[:space:]]*$/ {
    N
    b loop
  }
  s/\\chapter\{([^}]*)\}(\n[[:space:]]*)+\1/\\chapter{\1}/
}' *.tex
```
```
---

### 4. (Optional) Create a master LaTeX file

Make a file called `main.tex`:

```latex
\documentclass{book}
\begin{document}

\tableofcontents

\include{chapters/0001-split}
\include{chapters/0002-split}
\include{chapters/0003-split}
% add all chapters here...

\end{document}
```

Compile the book with:

```bash
pdflatex main.tex
```

---
```
