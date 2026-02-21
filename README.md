# Python Note Stats (Test Project)

A small Python CLI tool that analyzes a Markdown/text note and prints:

- Line count
- Word count
- Character count
- Estimated reading time
- Top frequent words

This was created as a connectivity/workflow test to confirm I can write code and documentation in your repo.

## File

- `python_note_stats.py` — main script (no external dependencies)

## Requirements

- Python 3.10+

## Usage

```bash
python3 python_note_stats.py /path/to/note.md
```

Optional flags:

```bash
python3 python_note_stats.py ./memory/2026-02-19.md --top 8 --wpm 220
```

- `--top` = number of top words to show (default `10`)
- `--wpm` = reading speed words per minute (default `200`)

## Example output

```text
Note stats for: memory/2026-02-19.md
============================================================
Lines            : 12
Words            : 97
Characters       : 516
Estimated read   : 0.49 minutes
Top words
  - memory: 4
  - identity: 2
```

## Notes on implementation

- Uses a simple regex tokenizer (`[a-zA-Z']+`)
- Filters common stop words for top-word analysis
- Includes structured functions and docstrings for easy extension

## Next improvements (if you want)

- Support directories (analyze all `.md` files)
- Export JSON/CSV output
- Add tests with `pytest`
- Make it installable with `pyproject.toml`
