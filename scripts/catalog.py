#!/usr/bin/env python3
"""Checks the extensions and writes index.json.

  python scripts/catalog.py check      only looks for mistakes
  python scripts/catalog.py build      also writes index.json

Needs Python 3.9 or newer and nothing else.
"""
import datetime
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIND = "extensions"
FILE = "extension.json"
DOWNLOAD = "https://github.com/Yet-Zio/yetCalc-extensions/releases/download/files/"
PARTS = {"settings": 30, "constants": 200, "functions": 200, "keys": 10, "tools": 50, "modes": 5, "graphs": 30, "units": 100}
NAMES = {"functions": "function", "constants": "constant", "keys": "set of keys", "tools": "tool", "modes": "mode", "graphs": "graph", "units": "unit"}
LICENSES = ["CC0-1.0", "CC-BY-4.0", "CC-BY-SA-4.0", "MIT", "Apache-2.0", "GPL-3.0-only", "GPL-3.0-or-later", "Unlicense"]
# The icons of the app, see FORMAT.md
ICONS = ["calculator", "percent", "money", "graph", "chart", "table", "ruler", "weight", "temperature", "pressure", "speed", "energy", "electricity", "time", "date",
         "history", "food", "drink", "home", "code", "electronics", "science", "atom",
         "fitness", "shapes", "star", "heart", "car", "dice", "music", "plant", "book"]
MAX_BYTES = 200_000


def read(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def check(name, data):
    """Returns the mistakes of one extension. Formulas are checked by the app when the file is added."""
    problems = []
    if data.get("format") != 1:
        problems.append('"format" has to be 1')
    if data.get("id") != name or not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,39}", name):
        problems.append('"id" and the folder have to be the same, with a-z, 0-9 and - and 2 to 40 characters')
    for key, length in (("name", 60), ("author", 60), ("license", 40), ("description", 1000), ("version", 20)):
        value = data.get(key)
        if not isinstance(value, str) or not value.strip() or len(value) > length:
            problems.append(f'"{key}" is missing or longer than {length} characters')
    if not isinstance(data.get("contact", ""), str) or len(data.get("contact", "")) > 200:
        problems.append('"contact" is longer than 200 characters')
    if data.get("license") not in LICENSES:
        problems.append('"license" has to be one of ' + ", ".join(LICENSES))
    for part, most in PARTS.items():
        items = data.get(part, [])
        if not isinstance(items, list) or len(items) > most or not all(isinstance(item, dict) for item in items):
            problems.append(f'"{part}" has to be a list with at most {most} objects')
            continue
        for item in items:
            title = item.get("title") if part == "keys" else item.get("name")
            if not isinstance(title, str) or not title.strip():
                problems.append(f'something in "{part}" has no name')
            if part == "keys" and len(item.get("keys", [])) != 9:
                problems.append(f'the keys "{title}" have to be 9')
    for place, item in [("the extension", data)] + [(f'"{item.get("name")}"', item) for part in ("tools", "modes") if isinstance(data.get(part), list) for item in data[part] if isinstance(item, dict)]:
        if "icon" in item and item["icon"] not in ICONS:
            problems.append(f'there is no icon "{item["icon"]}" for {place}, FORMAT.md has a list')
    unknown = set(data) - set(PARTS) - {"format", "id", "name", "author", "contact", "license", "description", "version", "icon"}
    if unknown:
        problems.append("the app does not know " + ", ".join(sorted(unknown)))
    if not any(data.get(part) for part in NAMES):
        problems.append("it adds nothing")
    return problems


def entry(name, data):
    counts = [(len(data.get(part, [])), word) for part, word in NAMES.items()]
    return {"icon": data.get("icon", ""), "adds": ", ".join(f"{count} {word if count == 1 else word.replace('set', 'sets') if word.startswith('set') else word + 's'}" for count, word in counts if count)}


# ---- The same for themes and extensions ----


def load(path, default):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return default


def main(command):
    folder = os.path.join(ROOT, KIND)
    index_path = os.path.join(ROOT, "index.json")
    old = {item["id"]: item for item in load(index_path, {"entries": []})["entries"]}
    downloads = load(os.path.join(ROOT, "stats.json"), {})
    entries, names, failed = [], {}, False

    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name, FILE)
        try:
            with open(path, "rb") as file:
                content = file.read()
            data = read(path)
            problems = check(name, data) if isinstance(data, dict) else ["this is not a JSON object"]
        except FileNotFoundError:
            content, data, problems = b"", {}, [f"{FILE} is missing"]
        except (UnicodeDecodeError, json.JSONDecodeError) as error:
            content, data, problems = b"", {}, [f"the file cannot be read: {error}"]
        others = [file for file in os.listdir(os.path.join(folder, name)) if file != FILE]
        if others:
            problems.append("there may be no other files: " + ", ".join(others))
        if b"\r" in content:
            problems.append("lines have to end with LF, not CRLF")
        if len(content) > MAX_BYTES:
            problems.append("the file is too large")
        title = str(data.get("name", "")).strip().lower()
        if title in names:
            problems.append(f"{names[title]} has the same name")
        names[title] = name
        for problem in problems:
            print(f"{KIND}/{name}: {problem}")
        if problems:
            failed = True
            continue

        item = {
            "id": name, "file": f"{KIND}/{name}/{FILE}", "sha256": hashlib.sha256(content).hexdigest(),
            "name": data["name"].strip(), "author": data["author"].strip(), "contact": data.get("contact", ""),
            "description": data.get("description", ""), "license": data["license"], "version": data.get("version", "1.0"),
            "added": old.get(name, {}).get("added") or datetime.date.today().isoformat(),
            "downloads": downloads.get(name, {}).get("total", 0),
        }
        item.update(entry(name, data))
        entries.append(item)

    if failed:
        sys.exit(1)
    print(f"{len(entries)} {KIND} are fine")
    if command == "build":
        with open(index_path, "w", encoding="utf-8", newline="\n") as file:
            json.dump({"format": 1, "download": DOWNLOAD, "entries": entries}, file, ensure_ascii=False, indent=2)
            file.write("\n")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("check", "build"):
        sys.exit(__doc__)
    main(sys.argv[1])
