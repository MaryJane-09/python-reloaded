# Python Reloaded

A Python text-processing program that reads a text file, applies formatting rules and writes the transformed text to another file. I implemented this project myself with peer support and minor AI-assisted debugging.

## Features

| Operation | Example |
| --- | --- |
| Hexadecimal conversion | `42 (hex)` → `66` |
| Binary conversion | `10 (bin)` → `2` |
| Uppercase | `hello (up)` → `HELLO` |
| Lowercase | `HELLO (low)` → `hello` |
| Capitalisation | `hello world (cap,2)` → `Hello World` |
| Article correction | `a apple` → `an apple` |
| Punctuation spacing | `hello , world` → `hello, world` |
| Quote spacing | Removes spaces inside paired single quotes |

## Run locally

Requires Python 3. No third-party libraries are needed.

```bash
git clone https://github.com/MaryJane-09/python-reloaded.git
cd python-reloaded
python main.py
```

Use `python3` instead if required on your system. Edit `input.txt` to try different text; the program writes the result to `output.txt`, replacing any previous output.

## Project structure

- `main.py` — file input/output and transformation order.
- `convert.py` — binary and hexadecimal conversions.
- `case.py` — uppercase, lowercase and capitalisation.
- `article.py` — simple vowel-based a/an rules.
- `punct.py` — punctuation spacing using regular expressions.
- `quote.py` — spacing inside single quotes.

## What I learned

Python functions, lists, loops, string manipulation, regular expressions, file handling and splitting a problem into separate modules.

The article rules are deliberately simple, and the current parser has limitations with malformed conversion markers and whitespace. Improving validation and adding automated tests are future steps.
