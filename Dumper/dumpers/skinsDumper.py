import re
from enum import Enum

def find_skins_block(text):
    start_pattern = re.compile(r"public const \w+ MedalAssistanceBronze = \d+;")
    end_pattern = re.compile(r"^}\s*$", re.MULTILINE)

    start_match = start_pattern.search(text)
    if not start_match:
        return -1, -1

    end_match = end_pattern.search(text, start_match.end())
    end_index = end_match.start() if end_match else len(text)

    return start_match.start(), end_index

def parse_constants(text, start, end):
    constant_pattern = re.compile(r"public const \w+ (?P<name>\w+) = (?P<value>\d+);")
    constants = {
        match.group("name"): int(match.group("value"))
        for match in constant_pattern.finditer(text[start:end])
    }
    return constants

def dump_skins():
    dump = open("assets/dump.cs", "rb").read().decode()
    start, end = find_skins_block(dump)
    parsed = parse_constants(dump, start, end)

    with open("skins_enum.py", "w+", encoding="utf-8") as f:
        f.write("from enum import Enum\n\n")
        f.write("class Skin(Enum):\n")
        for name, value in parsed.items():
            f.write(f"    {name} = {value}\n")
