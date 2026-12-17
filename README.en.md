<div align="center">

<a href="https://diveintosystems.ir/en/"><img src="docs/cover.jpg" alt="Cover of the Persian edition of Dive into Systems" width="220"></a>

# Dive into Systems — Persian (Farsi) Edition

**A Gentle Introduction to Computer Systems, translated into Persian**

[![License: CC BY-NC-ND 4.0](https://img.shields.io/badge/license-CC%20BY--NC--ND%204.0-lightgrey.svg)](LICENSE)
[![Latest release](https://img.shields.io/github/v/release/linux-command-line/diveintosystems-fa?label=release)](https://github.com/linux-command-line/diveintosystems-fa/releases/latest)
[![Website](https://img.shields.io/badge/website-diveintosystems.ir-0a3f70.svg)](https://diveintosystems.ir/en/)

[Read online](https://diveintosystems.ir/read/) · [Download PDF](https://diveintosystems.ir/download/) · [Glossary](https://diveintosystems.ir/glossary/) · [Report a problem](https://github.com/linux-command-line/diveintosystems-fa/issues/new/choose) · [فارسی](README.md)

</div>

## About

*Dive into Systems* is a free textbook on computer systems by Suzanne J. Matthews, Tia Newhall and Kevin C. Webb. It starts from a first programming course and explains what happens when a program runs: C programming, binary data representation, computer architecture, x86-64, IA32 and ARM assembly, the memory hierarchy, code optimization, operating systems, threads, OpenMP, CUDA and MPI.

This repository contains the **Persian translation** by Mohammad Mehdinejad, made with the authors' permission: the text of all 24 units, a 1,334-entry English-to-Persian glossary, the 327 figures, and the quality-control tools. The original English book is at [diveintosystems.org](https://diveintosystems.org/).

## Get the book

| File | Best for | Size | Download |
|---|---|---:|---|
| `diveintosystems-fa.pdf` | Reading on screens (200 ppi figures) | 29.7 MB | [latest](https://github.com/linux-command-line/diveintosystems-fa/releases/latest/download/diveintosystems-fa.pdf) · [v1.0.0](https://github.com/linux-command-line/diveintosystems-fa/releases/download/v1.0.0/diveintosystems-fa.pdf) |
| `diveintosystems-fa-max-quality.pdf` | Printing the book text | 61.9 MB | [latest](https://github.com/linux-command-line/diveintosystems-fa/releases/latest/download/diveintosystems-fa-max-quality.pdf) · [v1.0.0](https://github.com/linux-command-line/diveintosystems-fa/releases/download/v1.0.0/diveintosystems-fa-max-quality.pdf) |
| `diveintosystems-fa-cover-wrap.pdf` | Printing the cover (back, spine and front on one sheet) | 4.4 MB | [latest](https://github.com/linux-command-line/diveintosystems-fa/releases/latest/download/diveintosystems-fa-cover-wrap.pdf) · [v1.0.0](https://github.com/linux-command-line/diveintosystems-fa/releases/download/v1.0.0/diveintosystems-fa-cover-wrap.pdf) |

Trim size is 176 × 250 mm and the PDF has 1,172 pages. Print at 100 % / "actual size". Everything is free.

## Repository layout

```text
book/front/        front matter (about the translation, prefaces, authors, …)
book/chapters/     chapters 0–15, one HTML file per chapter
book/appendices/   appendices 1 and 2
book/data/         glossary.json, toc.json, slugs.json, images.json
book/MANIFEST.json join order and SHA-256 of every source file
images/            the book's figures (the website loads them from here)
docs/              cover, social preview image, plain-text glossary
tools/book.py      verify, join and stats for the book source
```

Requirements: Python 3.8+, no packages.

```bash
python3 tools/book.py verify      # source integrity, ids, images, glossary
python3 tools/book.py join        # build build/book.content.html
python3 tools/book.py stats
```

Please do not rename `images/` or the `main` branch: the website loads every figure from `raw.githubusercontent.com/linux-command-line/diveintosystems-fa/refs/heads/main/images/` (with jsDelivr as a fallback).

## Reporting errors

Found a typo, a mistranslation or an inconsistent term? [Open an issue](https://github.com/linux-command-line/diveintosystems-fa/issues/new/choose). See [CONTRIBUTING.md](CONTRIBUTING.md) (in Persian) for how to send a fix.

## License and citation

Released under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) with the authors' permission: you may share the unmodified translation non-commercially with attribution; you may not sell it or publish modified versions. For anything beyond that, [ask first](https://diveintosystems.ir/contact/). GitHub's "Cite this repository" button reads [CITATION.cff](CITATION.cff).

Suggested credit: *Dive into Systems*, by Suzanne J. Matthews, Tia Newhall and Kevin C. Webb; Persian translation by Mohammad Mehdinejad, with the authors' permission; CC BY-NC-ND 4.0; diveintosystems.ir.

## Links

[Website](https://diveintosystems.ir/en/) · [Read online](https://diveintosystems.ir/read/) · [Glossary](https://diveintosystems.ir/glossary/) · [About](https://diveintosystems.ir/about/) · [Contact](https://diveintosystems.ir/contact/) · [Releases](https://github.com/linux-command-line/diveintosystems-fa/releases) · [Original book](https://diveintosystems.org/) · [Translator](https://mehdinejad.id.ir)
