#!/usr/bin/env python3
"""Compare the tables and sentences in the pages with the source files."""
import ast
import itertools
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCALE = ROOT / "locale"
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE",
           "nl-NL", "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def lines(path):
    return [line.strip() for line in read(path).splitlines() if line.strip()]


def expand(template):
    """All sentences of one intent line."""
    parts = []
    for token in re.split(r"(\([^()]*\)|\[[^\[\]]*\])", template):
        if token.startswith("("):
            parts.append(token[1:-1].split("|"))
        elif token.startswith("["):
            parts.append(["", token[1:-1]])
        else:
            parts.append([token])
    return {" ".join("".join(p).split()) for p in itertools.product(*parts)}


def sentences(lang):
    out = set()
    for line in lines(f"locale/{lang}/speedtest_intent.intent"):
        out |= expand(line)
    return out


def rows(text, header):
    """Cells of each row of the table whose first header cells are `header`."""
    found = []
    inside = False
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|"):
            inside = False
        elif cells[:len(header)] == header:
            inside = True
        elif inside and not set(line) <= set("|:- "):
            found.append(cells)
    check(found, f"no table with header {header}")
    return found


readme = read("README.md")
commands = read("docs/voice-commands.md")
test_page = read("docs/speed-test.md")

# Answers
dialogs = {name: lines(f"locale/en-US/{name}.dialog")[0]
           for name in ("running", "result", "ping", "error")}
readme_answers = [r[1].strip('"') for r in rows(readme, ["When", "It answers"])]
check(readme_answers == list(dialogs.values()), "README answers differ from en-US dialogs")
page_answers = {r[1].strip("`")[:-len(".dialog")]: r[2].strip('"')
                for r in rows(commands, ["When", "Dialog file"])}
check(page_answers == dialogs, "voice-commands answers differ from en-US dialogs")

# Sentences in the README
said = re.findall(r'^- "([^"]+)"$', readme, re.M)
for sentence in said:
    check(sentence in sentences("en-US"), f"README: not an en-US sentence: {sentence}")
others = re.findall(r'"([^"]+)" \(([a-z]{2}-[A-Z]{2})\)', readme)
for sentence, lang in others:
    check(sentence in sentences(lang), f"README: not a {lang} sentence: {sentence}")

# First en-US line quoted on the page
quoted = commands.split("```text\n")[1].split("\n```")[0]
check(quoted == lines("locale/en-US/speedtest_intent.intent")[0], "quoted en-US line differs")

# Language table
table = rows(commands, ["Language", "Code"])
codes = [r[1] for r in table]
shipped = sorted(p.name for p in LOCALE.iterdir() if p.is_dir())
expected = LEADERS + [c for c in shipped if c not in LEADERS]
check(codes == expected, f"language order or set differs: {codes} != {expected}")
for _, code, sentence, count in table:
    if code not in shipped:
        check(sentence == "not supported", f"{code}: no locale, but the table gives a sentence")
        continue
    check(sentence.strip('"') in sentences(code), f"{code}: not a sentence of the file: {sentence}")
    real = len(lines(f"locale/{code}/speedtest_intent.intent"))
    check(count == str(real), f"{code}: {count} lines in the table, {real} in the file")

# Faceplate calls, in source order
tree = ast.parse(read("__init__.py"))
calls = []
for node in ast.walk(tree):
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
            and ast.unparse(node.func.value) == "self.enclosure"):
        args = ", ".join(repr(a.value).replace("'", '"') for a in node.args
                         if isinstance(a, ast.Constant))
        name = node.func.attr + (f"({args})" if args else "")
        calls.append((node.lineno, name))
calls = [name for _, name in sorted(calls)]
documented = [r[0].strip("`") for r in rows(test_page, ["Call"])]
check(documented == calls, f"faceplate calls differ: {documented} != {calls}")

# Intent, screen animation, screen text and package names
source = read("__init__.py")
for needle in ('"speedtest_intent.intent"', 'show_animated_image("wifi-speed.gif")',
               r'f"UP: {upspeed} MB/S\nDOWN: {downspeed} MB/S"', "time.sleep(2)"):
    check(needle in source, f"__init__.py: missing {needle}")
check((ROOT / "gui/all/wifi-speed.gif").is_file(), "animation file is missing")
project = tomllib.loads(read("pyproject.toml"))["project"]
check(f"--prerelease=allow {project['name']}\n" in readme, "README install line differs")
entry = list(project["entry-points"]["opm.skill"])
check(entry == ["ovos-skill-speedtest.openvoiceos"], f"entry point differs: {entry}")
check(entry[0] in read("AGENTS.md"), "AGENTS.md does not name the entry point")

print(f"compared: {len(dialogs)} dialogs, {len(said) + len(others)} README sentences, "
      f"{len(table)} language rows, {len(calls)} faceplate calls")
for error in errors:
    print(error)
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
