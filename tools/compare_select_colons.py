#!/usr/bin/env python3
"""Compare colon separators in select/prompt/menu against a git baseline.

rAthena menus split options on ':'. During the Spanish translation some of
those separators disappeared, so a multi-option menu collapsed into one
entry. This script extracts select/prompt/menu calls from the working tree
and from a git revision, then reports calls whose colon counts differ.

The default baseline is the first parent of merge
1f51f3001e0639d517ca182235992984455c1a64, which is the last tree before that
translation merge landed. NPC files are read as ISO-8859-1.

Examples:
  python3 tools/compare_select_colons.py npc/quests/quests_moscovia.txt
  python3 tools/compare_select_colons.py npc/quests npc/cities
  python3 tools/compare_select_colons.py --base 1f51f300^1 npc
  python3 tools/compare_select_colons.py --self-test
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from dataclasses import dataclass

DEFAULT_MERGE = "1f51f3001e0639d517ca182235992984455c1a64"
DEFAULT_BASE = DEFAULT_MERGE + "^1"
CALL_NAMES = ("select", "prompt", "menu")


@dataclass
class MenuCall:
    kind: str
    line: int
    text: str
    colons: int
    options: int | None
    dynamic: bool


def decode_script(data: bytes) -> str:
    return data.decode("latin-1")


def strip_comments(source: str) -> str:
    """Remove // and /* */ comments, keeping newlines and string literals."""
    out: list[str] = []
    index = 0
    length = len(source)
    while index < length:
        char = source[index]
        if char == '"':
            end = index + 1
            while end < length and source[end] != '"':
                end += 2 if source[end] == "\\" else 1
            out.append(source[index : min(end + 1, length)])
            index = end + 1
        elif source.startswith("//", index):
            end = source.find("\n", index)
            index = length if end == -1 else end
        elif source.startswith("/*", index):
            end = source.find("*/", index + 2)
            chunk = source[index : length if end == -1 else end + 2]
            out.append("\n" * chunk.count("\n"))
            index = length if end == -1 else end + 2
        else:
            out.append(char)
            index += 1
    return "".join(out)


def line_number(source: str, index: int) -> int:
    return source.count("\n", 0, index) + 1


def skip_string(source: str, index: int) -> int:
    """Return the index after a string that starts at index."""
    index += 1
    length = len(source)
    while index < length and source[index] != '"':
        index += 2 if source[index] == "\\" else 1
    return min(index + 1, length)


def is_ident_char(char: str) -> bool:
    return char.isalnum() or char == "_"


def find_calls(source: str) -> list[MenuCall]:
    stripped = strip_comments(source)
    calls: list[MenuCall] = []
    index = 0
    length = len(stripped)
    while index < length:
        char = stripped[index]
        if char == '"':
            index = skip_string(stripped, index)
            continue
        matched = None
        for name in CALL_NAMES:
            end = index + len(name)
            if stripped[index:end].lower() != name:
                continue
            before_ok = index == 0 or not is_ident_char(stripped[index - 1])
            after_ok = end == length or not is_ident_char(stripped[end])
            if before_ok and after_ok:
                matched = name
                break
        if matched is None:
            index += 1
            continue
        cursor = index + len(matched)
        while cursor < length and stripped[cursor] in " \t\r\n":
            cursor += 1
        if matched in ("select", "prompt"):
            if cursor >= length or stripped[cursor] != "(":
                index += 1
                continue
            end = scan_until_close_paren(stripped, cursor)
        else:
            end = scan_until_semicolon(stripped, cursor)
        if end is None:
            index += 1
            continue
        text = " ".join(stripped[index:end].split())
        colons, options, dynamic = measure_call(matched, stripped[index:end])
        calls.append(
            MenuCall(
                kind=matched,
                line=line_number(stripped, index),
                text=text,
                colons=colons,
                options=options,
                dynamic=dynamic,
            )
        )
        index = end
    return calls


def scan_until_close_paren(source: str, open_index: int) -> int | None:
    depth = 0
    index = open_index
    length = len(source)
    while index < length:
        char = source[index]
        if char == '"':
            index = skip_string(source, index)
            continue
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                return index + 1
        index += 1
    return None


def scan_until_semicolon(source: str, start: int) -> int | None:
    depth = 0
    index = start
    length = len(source)
    while index < length:
        char = source[index]
        if char == '"':
            index = skip_string(source, index)
            continue
        if char == "(":
            depth += 1
        elif char == ")":
            depth = max(0, depth - 1)
        elif char == ";" and depth == 0:
            return index + 1
        index += 1
    return None


def split_args(source: str) -> list[str]:
    args: list[str] = []
    current: list[str] = []
    depth = 0
    index = 0
    length = len(source)
    while index < length:
        char = source[index]
        if char == '"':
            end = skip_string(source, index)
            current.append(source[index:end])
            index = end
            continue
        if char == "(":
            depth += 1
        elif char == ")":
            depth = max(0, depth - 1)
        if char == "," and depth == 0:
            args.append("".join(current).strip())
            current = []
            index += 1
            continue
        current.append(char)
        index += 1
    tail = "".join(current).strip()
    if tail:
        args.append(tail)
    return args


def string_literals(expr: str) -> list[str]:
    values: list[str] = []
    index = 0
    length = len(expr)
    while index < length:
        if expr[index] != '"':
            index += 1
            continue
        end = skip_string(expr, index)
        raw = expr[index + 1 : end - 1]
        values.append(raw.replace('\\"', '"').replace("\\\\", "\\"))
        index = end
    return values


def is_pure_string_expr(expr: str) -> bool:
    """True when the argument is only string literals joined by +."""
    index = 0
    length = len(expr)
    expect_string = True
    saw_string = False
    while index < length:
        char = expr[index]
        if char in " \t\r\n":
            index += 1
            continue
        if expect_string:
            if char != '"':
                return False
            index = skip_string(expr, index)
            saw_string = True
            expect_string = False
            continue
        if char == "+":
            expect_string = True
            index += 1
            continue
        return False
    return saw_string and not expect_string


def concat_string_expr(expr: str) -> str:
    return "".join(string_literals(expr))


def count_displayed_options(text: str) -> int:
    """Count displayed menu options the same way as menu_countoptions()."""
    count = 0
    index = 0
    length = len(text)
    while index < length and text[index] == ":":
        index += 1
    while index < length:
        count += 1
        while index < length and text[index] != ":":
            index += 1
        while index < length and text[index] == ":":
            index += 1
    return count


def measure_call(kind: str, text: str) -> tuple[int, int | None, bool]:
    if kind in ("select", "prompt"):
        open_index = text.find("(")
        close_index = text.rfind(")")
        inner = text[open_index + 1 : close_index] if open_index != -1 and close_index != -1 else ""
        args = split_args(inner)
        option_args = args
    else:
        body = text[len("menu") :]
        if body.endswith(";"):
            body = body[:-1]
        args = split_args(body)
        option_args = args[0::2]

    colons = 0
    options = 0
    dynamic = False
    for arg in option_args:
        literals = string_literals(arg)
        colons += sum(literal.count(":") for literal in literals)
        if is_pure_string_expr(arg):
            options += count_displayed_options(concat_string_expr(arg))
        elif literals:
            # Concatenation or implode: colon count is still useful, option
            # count is not fully known without evaluating variables.
            dynamic = True
        elif arg:
            dynamic = True
    return colons, (None if dynamic else options), dynamic


def git_show(repo: str, rev: str, path: str) -> str | None:
    result = subprocess.run(
        ["git", "-C", repo, "show", f"{rev}:{path}"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        return None
    return decode_script(result.stdout)


def collect_files(paths: list[str]) -> list[str]:
    files: list[str] = []
    for path in paths:
        if os.path.isdir(path):
            for root, _, names in os.walk(path):
                files.extend(
                    os.path.join(root, name) for name in names if name.endswith(".txt")
                )
        elif os.path.isfile(path):
            files.append(path)
        else:
            raise FileNotFoundError(path)
    return sorted(set(os.path.normpath(path) for path in files))


def pair_calls(before: list[MenuCall], after: list[MenuCall]) -> list[tuple[MenuCall | None, MenuCall | None]]:
    pairs: list[tuple[MenuCall | None, MenuCall | None]] = []
    for kind in CALL_NAMES:
        left = [call for call in before if call.kind == kind]
        right = [call for call in after if call.kind == kind]
        shared = min(len(left), len(right))
        for index in range(shared):
            pairs.append((left[index], right[index]))
        for call in left[shared:]:
            pairs.append((call, None))
        for call in right[shared:]:
            pairs.append((None, call))
    return pairs


def format_call(call: MenuCall | None) -> str:
    if call is None:
        return "(ausente)"
    options = "?" if call.options is None else str(call.options)
    dynamic = " dynamic" if call.dynamic else ""
    return f"L{call.line} colons={call.colons} options={options}{dynamic}  {call.text}"


def compare_file(repo: str, base: str, path: str) -> tuple[int, list[str]]:
    rel = os.path.relpath(path, repo).replace(os.sep, "/")
    with open(path, "rb") as handle:
        current = decode_script(handle.read())
    original = git_show(repo, base, rel)
    reports: list[str] = []
    if original is None:
        reports.append(f"{rel}: no está en {base}")
        return 0, reports

    before = find_calls(original)
    after = find_calls(current)
    mismatches = 0
    if len(before) != len(after):
        reports.append(
            f"{rel}: cantidad de llamadas distinta (antes {len(before)}, ahora {len(after)})"
        )
    for old, new in pair_calls(before, after):
        if old is None or new is None:
            mismatches += 1
            reports.append(f"{rel}: llamada sin pareja")
            reports.append(f"  antes: {format_call(old)}")
            reports.append(f"  ahora: {format_call(new)}")
            continue
        if old.colons == new.colons and old.options == new.options:
            continue
        mismatches += 1
        reports.append(f"{rel}: {new.kind} con separadores distintos")
        reports.append(f"  antes: {format_call(old)}")
        reports.append(f"  ahora: {format_call(new)}")
    return mismatches, reports


def self_test() -> int:
    original = '''
	if(select("Look around.:Go back to the mainland.") == 1) {
		end;
	}
	prompt("Yes:No");
	menu "Yes:No",-;
'''
    broken = '''
	if(select("Mira alrededor. Vuelve al continente.") == 1) {
		end;
	}
	prompt("Sí:No");
	menu "Sí:No",-;
'''
    before = find_calls(original)
    after = find_calls(broken)
    assert [call.kind for call in before] == ["select", "prompt", "menu"]
    assert before[0].colons == 1 and before[0].options == 2
    assert after[0].colons == 0 and after[0].options == 1
    assert after[1].colons == 1 and after[2].colons == 1
    rewritten = find_calls('select("Yes","No");')
    assert rewritten[0].colons == 0 and rewritten[0].options == 2
    concat = find_calls('select("A:"+.@x$+":B");')
    assert concat[0].colons == 2 and concat[0].dynamic
    commented = find_calls('// select("A:B");\nselect("A:B");')
    assert len(commented) == 1 and commented[0].colons == 1
    print("self-test ok")
    return 0


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compara los ':' de select/prompt/menu contra una revisión git."
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="Archivos o directorios .txt a revisar. Obligatorio salvo --self-test.",
    )
    parser.add_argument(
        "--base",
        default=DEFAULT_BASE,
        help=f"Revisión original. Por defecto {DEFAULT_BASE}",
    )
    parser.add_argument(
        "--repo",
        default=os.path.abspath(os.path.join(os.path.dirname(__file__), "..")),
        help="Raíz del repositorio git.",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Ejecuta comprobaciones internas del parser y sale.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.self_test:
        return self_test()
    if not args.paths:
        print("Indica al menos un archivo o directorio. Ejemplo:", file=sys.stderr)
        print("  python3 tools/compare_select_colons.py npc/quests/quests_moscovia.txt", file=sys.stderr)
        return 2

    repo = os.path.abspath(args.repo)
    files = collect_files(args.paths)
    total_mismatches = 0
    scanned = 0
    missing_base = 0
    for path in files:
        abs_path = os.path.abspath(path)
        mismatches, reports = compare_file(repo, args.base, abs_path)
        scanned += 1
        if reports and reports[0].endswith(f"no está en {args.base}"):
            missing_base += 1
        if reports:
            print("\n".join(reports))
            print()
        total_mismatches += mismatches

    print(
        f"{scanned} archivos revisados, {total_mismatches} diferencias, "
        f"{missing_base} sin original en {args.base}"
    )
    return 1 if total_mismatches else 0


if __name__ == "__main__":
    sys.exit(main())
