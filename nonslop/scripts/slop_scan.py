#!/usr/bin/env python3
"""Hard-max slop scanner for the nonslop skill.

Finds the mechanically detectable slop patterns in a file or directory.
Exit code 1 means the artifact is blocked; 0 means the scanner found nothing.

Usage:
    python3 slop_scan.py <path> [--json]

The scanner is deliberately strict: false positives are acceptable, missed
slop is not. The session decides which hits are real, but it has to justify
each exception to the user.
"""

import argparse
import json
import os
import re
import sys

SKIP_DIRS = {".git", "node_modules", "dist", "build", ".venv", "venv",
             "__pycache__", ".next", ".turbo", "coverage", ".pytest_cache"}
EXTS = {".html", ".htm", ".css", ".scss", ".sass", ".tsx", ".jsx", ".ts",
        ".js", ".vue", ".svelte", ".md", ".mdx", ".txt", ".py", ".astro"}
TEXT_EXTS = {".md", ".mdx", ".txt"}

EMOJI = re.compile(
    "[" "\U0001F300-\U0001FAFF" "\U00002700-\U000027BF" "\U0001F000-\U0001F2FF"
    "\U00002600-\U000026FF" "\U0000FE0F" "]")

FILLER = [
    "в современном мире", "стоит отметить", "давайте разберёмся",
    "давайте разберемся", "как вы знаете", "в наше время",
    "не просто", "играет ключевую роль", "играет важную роль",
    "в заключение", "подводя итог", "как никогда",
    "in today's world", "it's worth noting", "let's dive in",
    "in conclusion", "at the end of the day", "game-changer",
]

BUREAUCRATIC = [
    "данный", "данная", "данное", "данном", "данную",
    "является", "являются", "осуществляет", "осуществлять",
    "обеспечивает", "в рамках", "с целью", "в целях",
    "необходимо отметить", "в связи с тем",
]

FAKE_BADGE = re.compile(r">\s*(LIVE|NEW|BETA|AI|HOT|PRO|SOON)\s*<")
LOREM = re.compile(r"lorem ipsum|placeholder text|sample text|"
                   r"ваш текст здесь|текст-заглушка", re.IGNORECASE)

PURPLE = re.compile(
    r"#(?:7c3aed|8b5cf6|6366f1|4f46e5|a78bfa|6d28d9|9333ea|5b21b6|"
    r"7e22ce|818cf8|c084fc)\b", re.IGNORECASE)
GRADIENT = re.compile(r"(linear|radial|conic)-gradient\s*\(", re.IGNORECASE)

OFF_GRID_CSS = re.compile(
    r"(?:padding|margin|gap|row-gap|column-gap)"
    r"(?:-(?:top|right|bottom|left|inline|block))?\s*:\s*([^;{}]+)")
PX = re.compile(r"(-?\d*\.?\d+)px")
REM = re.compile(r"(-?\d*\.?\d+)rem")
ARBITRARY = re.compile(
    r"-?(?:m|p|gap|space)[trblxy]?-\[(-?\d*\.?\d+)px\]")
ALLOWED_REM = {0, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 3.5, 4, 5, 6}
RADIUS = re.compile(r"border-radius\s*:\s*([^;{}]+)")

HEAVY_SHADOW = re.compile(r"box-shadow\s*:\s*([^;{}]+)")
SHADOW_NUM = re.compile(r"(-?\d*\.?\d+)px")

TRANSITION_ALL = re.compile(r"transition-all|transition\s*:\s*all\b")
HOVER_SCALE = re.compile(r"hover:scale-|group-hover:scale-")
HOVER_SCALE_CSS = re.compile(r":hover[^{}]*\{[^}]*\bscale\s*\(", re.IGNORECASE)
EMPTY_CATCH = re.compile(r"catch\s*(?:\([^)]*\))?\s*\{\s*\}")

CTA_TEXT = re.compile(r"<(button|a)\b[^>]*>(.*?)</\1>", re.IGNORECASE | re.DOTALL)
ACTION_WORDS = ("скачать", "начать", "попробовать", "записаться", "купить",
                "получить", "заказать", "download", "get started", "sign up",
                "try", "buy", "start")


def iter_files(root):
    if os.path.isfile(root):
        yield root
        return
    for base, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in sorted(files):
            if os.path.splitext(name)[1].lower() in EXTS:
                path = os.path.join(base, name)
                if os.path.getsize(path) <= 1_000_000:
                    yield path


def strip_markup(text):
    text = re.sub(r"<style\b.*?</style>", " ", text, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r"<script\b.*?</script>", " ", text, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r"<[^>]+>", " ", text)
    return text


def add(hits, path, line, rule, snippet):
    hits.append({"file": path, "line": line, "rule": rule,
                 "snippet": snippet.strip()[:140]})


def scan(path, hits):
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        text = handle.read()
    ext = os.path.splitext(path)[1].lower()
    lines = text.splitlines()

    for index, line in enumerate(lines, 1):
        if EMOJI.search(line):
            add(hits, path, index, "emoji", line)

    prose = strip_markup(text) if ext in (".html", ".htm", ".css", ".tsx",
                                          ".jsx", ".vue", ".svelte", ".astro") else text
    low = prose.lower()
    for phrase in FILLER:
        position = low.find(phrase)
        if position != -1:
            line = prose[:position].count("\n") + 1
            add(hits, path, line, "filler phrase: {}".format(phrase), phrase)

    for phrase in BUREAUCRATIC:
        position = low.find(phrase)
        if position != -1:
            line = prose[:position].count("\n") + 1
            add(hits, path, line, "bureaucratic phrase: {}".format(phrase),
                prose[max(0, position - 30):position + 60])

    if ext in TEXT_EXTS:
        for index, line in enumerate(lines, 1):
            if "!" in line or "！" in line:
                add(hits, path, index, "exclamation mark", line)
    else:
        prose_clean = prose.replace("!important", "")
        for mark in ("!", "！"):
            position = prose_clean.find(mark)
            if position != -1:
                line = prose_clean[:position].count("\n") + 1
                add(hits, path, line, "exclamation mark",
                    prose_clean[max(0, position - 40):position + 40])

    for index, line in enumerate(lines, 1):
        if LOREM.search(line):
            add(hits, path, index, "placeholder copy", line)
        if FAKE_BADGE.search(line):
            add(hits, path, index, "fake status badge", line)
        if re.search(r"font-family[^;{]*\bInter\b", line, re.IGNORECASE):
            add(hits, path, index, "Inter font", line)
        if "background-clip" in line and "text" in line.lower():
            add(hits, path, index, "gradient text", line)
        if TRANSITION_ALL.search(line):
            add(hits, path, index, "transition-all", line)
        if HOVER_SCALE.search(line):
            add(hits, path, index, "hover scale", line)
        if EMPTY_CATCH.search(line):
            add(hits, path, index, "empty catch", line)
        for match in ARBITRARY.finditer(line):
            value = float(match.group(1))
            if value and value % 4 != 0:
                add(hits, path, index, "off-grid spacing {}px".format(value), line)
        if PURPLE.search(line) and GRADIENT.search(line):
            add(hits, path, index, "purple gradient", line)

    for match in OFF_GRID_CSS.finditer(text):
        values = match.group(1)
        for raw in PX.findall(values):
            value = float(raw)
            if value and value % 4 != 0:
                line = text[:match.start()].count("\n") + 1
                add(hits, path, line, "off-grid spacing {}px".format(raw),
                    match.group(0))
        for raw in REM.findall(values):
            value = float(raw)
            if value and value not in ALLOWED_REM:
                line = text[:match.start()].count("\n") + 1
                add(hits, path, line, "off-grid spacing {}rem".format(raw),
                    match.group(0))

    for match in RADIUS.finditer(text):
        values = match.group(1)
        for raw in PX.findall(values):
            value = float(raw)
            if value and value % 4 != 0 and value < 999:
                line = text[:match.start()].count("\n") + 1
                add(hits, path, line, "off-scale radius {}px".format(raw),
                    match.group(0))

    for match in HEAVY_SHADOW.finditer(text):
        numbers = [float(n) for n in SHADOW_NUM.findall(match.group(1))]
        blur = numbers[1] if len(numbers) >= 2 else 0.0
        if blur >= 32:
            line = text[:match.start()].count("\n") + 1
            add(hits, path, line, "heavy shadow", match.group(0))

    for match in HOVER_SCALE_CSS.finditer(text):
        line = text[:match.start()].count("\n") + 1
        add(hits, path, line, "hover scale", match.group(0))

    if re.search(r"@keyframes|animation\s*:", text) and \
            "prefers-reduced-motion" not in text:
        match = re.search(r"@keyframes|animation\s*:", text)
        line = text[:match.start()].count("\n") + 1
        add(hits, path, line, "animation without prefers-reduced-motion",
            match.group(0))

    if ext in (".html", ".htm", ".tsx", ".jsx", ".vue", ".svelte", ".astro"):
        counts = {}
        for match in CTA_TEXT.finditer(text):
            label = re.sub(r"<[^>]+>", " ", match.group(2))
            label = re.sub(r"\s+", " ", label).strip().lower()
            if len(label) < 40 and any(word in label for word in ACTION_WORDS):
                counts.setdefault(label, []).append(match.start())
        for label, positions in counts.items():
            if len(positions) >= 3:
                line = text[:positions[2]].count("\n") + 1
                add(hits, path, line,
                    "repeated CTA '{}' x{}".format(label, len(positions)), label)


def main():
    parser = argparse.ArgumentParser(description="hard-max slop scanner")
    parser.add_argument("path")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if not os.path.exists(args.path):
        sys.exit("error: no such path: {}".format(args.path))

    hits = []
    for path in iter_files(args.path):
        scan(path, hits)

    if args.json:
        print(json.dumps({"hits": hits, "count": len(hits)}, ensure_ascii=False,
                         indent=2))
    else:
        if not hits:
            print("clean: 0 violations")
        for hit in hits:
            print("{}:{} — {} — {}".format(hit["file"], hit["line"],
                                           hit["rule"], hit["snippet"]))
        if hits:
            print("\nblocked: {} violation(s) in {} file(s)".format(
                len(hits), len({h["file"] for h in hits})))
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
