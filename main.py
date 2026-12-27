#!/usr/bin/env python3
"""Balanced brackets checker: one true/false line per input line.

Only ( ) [ ] { } count, wherever they stand; every other byte is
ignored. Lines end at LF only. A stack of openers decides balance.
"""
import os

OPEN = {40: 41, 91: 93, 123: 125}          # ( [ { -> matching closer
CLOSE = {41, 93, 125}                      # ) ] }


def balanced(line):
    stack = []
    for byte in line:
        if byte in OPEN:
            stack.append(OPEN[byte])
        elif byte in CLOSE:
            if not stack or stack.pop() != byte:
                return False
    return not stack


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [n for n in os.listdir(in_dir) if n.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()                        # trailing LF ends last line
    answers = ["true" if balanced(line) else "false" for line in lines]
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("".join(answer + "\n" for answer in answers))


if __name__ == "__main__":
    main()

# Revision 2026-12-27: re-ran locally, output verified.
