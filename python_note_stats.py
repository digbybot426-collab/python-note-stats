#!/usr/bin/env python3
"""python_note_stats.py

A tiny utility that scans Markdown files and reports simple writing metrics.

Features:
- Counts lines, words, and characters
- Estimates reading time (default 200 words/minute)
- Shows top N most frequent words (ignoring common stop words)

Usage:
    python3 python_note_stats.py /path/to/file.md
    python3 python_note_stats.py ./memory/2026-02-19.md --top 8 --wpm 220
"""

from __future__ import annotations

import argparse
import collections
import pathlib
import re
import sys
from dataclasses import dataclass


STOP_WORDS = {
    "the", "a", "an", "and", "or", "to", "of", "in", "on", "for", "with",
    "is", "are", "was", "were", "be", "been", "it", "this", "that", "as",
    "at", "by", "from", "you", "your", "we", "our", "i", "me", "my", "they",
    "them", "their", "he", "she", "his", "her", "but", "if", "so", "not",
}


@dataclass
class NoteStats:
    """Container for note statistics."""

    path: pathlib.Path
    line_count: int
    word_count: int
    char_count: int
    reading_minutes: float
    top_words: list[tuple[str, int]]


def tokenize(text: str) -> list[str]:
    """Split text into lowercase word tokens.

    Keeps alphabetic words and apostrophes (e.g. "don't").
    """
    return re.findall(r"[a-zA-Z']+", text.lower())


def analyze_note(path: pathlib.Path, top_n: int, wpm: int) -> NoteStats:
    """Analyze a markdown/text file and return summary stats."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    tokens = tokenize(text)

    filtered = [t for t in tokens if t not in STOP_WORDS and len(t) > 2]
    freq = collections.Counter(filtered)

    return NoteStats(
        path=path,
        line_count=len(lines),
        word_count=len(tokens),
        char_count=len(text),
        reading_minutes=(len(tokens) / max(wpm, 1)),
        top_words=freq.most_common(top_n),
    )


def format_report(stats: NoteStats) -> str:
    """Render the stats as a human-friendly terminal report."""
    top_words_block = "\n".join(
        f"  - {word}: {count}" for word, count in stats.top_words
    ) or "  (no significant words found)"

    return (
        f"Note stats for: {stats.path}\n"
        f"{'=' * 60}\n"
        f"Lines            : {stats.line_count}\n"
        f"Words            : {stats.word_count}\n"
        f"Characters       : {stats.char_count}\n"
        f"Estimated read   : {stats.reading_minutes:.2f} minutes\n"
        f"Top words\n"
        f"{top_words_block}\n"
    )


def build_parser() -> argparse.ArgumentParser:
    """Create CLI parser."""
    parser = argparse.ArgumentParser(
        description="Analyze Markdown notes and show quick writing stats.")
    parser.add_argument("path", type=pathlib.Path, help="Path to a markdown/text file")
    parser.add_argument("--top", type=int, default=10, help="Top N frequent words (default: 10)")
    parser.add_argument("--wpm", type=int, default=200, help="Reading speed words/min (default: 200)")
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.path.exists():
        print(f"Error: file not found: {args.path}", file=sys.stderr)
        return 1
    if not args.path.is_file():
        print(f"Error: not a file: {args.path}", file=sys.stderr)
        return 1

    stats = analyze_note(args.path, top_n=max(args.top, 1), wpm=max(args.wpm, 1))
    print(format_report(stats))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
