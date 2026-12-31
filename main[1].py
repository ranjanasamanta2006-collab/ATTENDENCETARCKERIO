"""Command-line attendance tracker."""
import json
from pathlib import Path

from calculator import can_skip, need_to_attend, percentage

DATA_FILE = Path(__file__).with_name("attendance.json")


def load():
    try:
        return json.loads(DATA_FILE.read_text())
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        raise SystemExit(f"{DATA_FILE.name} is damaged. Fix or delete it, then retry.")


def save(data):
    DATA_FILE.write_text(json.dumps(data, indent=2))


def ask_int(prompt, low, high, default=None):
    while True:
        text = input(prompt).strip()
        if not text and default is not None:
            return default
        if text.isdecimal() and low <= int(text) <= high:
            return int(text)
        print(f"Enter a whole number from {low} to {high}.")


def add_subject(data):
    name = input("Subject name: ").strip()
    if not name or name in data:
        print("Name is empty or already exists.")
        return
    total = ask_int("Classes held so far: ", 0, 10000)
    attended = ask_int("Classes attended: ", 0, total)
    required = ask_int("Required % [75]: ", 1, 100, default=75)
    data[name] = {"attended": attended, "total": total, "required": required}
    save(data)


def pick(data):
    names = list(data)
    if not names:
        print("No subjects yet.")
        return None
    for i, name in enumerate(names, 1):
        print(f"{i}. {name}")
    return names[ask_int("Choose: ", 1, len(names)) - 1]


def mark(data):
    name = pick(data)
    if name:
        present = input("Attended this class? (y/n): ").strip().lower()
        if present not in ("y", "n"):
            print("Nothing changed.")
            return
        data[name]["total"] += 1
        data[name]["attended"] += present == "y"
        save(data)


def report(data):
    if not data:
        print("No subjects yet.")
    for name, s in data.items():
        a, t, r = s["attended"], s["total"], s["required"]
        need = need_to_attend(a, t, r)
        if t == 0:
            advice = "no classes held yet"
        elif need == 0:
            advice = f"you can skip {can_skip(a, t, r)} class(es)"
        elif need is None:
            advice = "100% is no longer possible"
        else:
            advice = f"attend the next {need} class(es)"
        print(f"{name}: {a}/{t} ({percentage(a, t):.2f}%, need {r}%) -> {advice}")


def delete(data):
    name = pick(data)
    if name and input(f"Delete {name}? (y/n): ").strip().lower() == "y":
        del data[name]
        save(data)


def main():
    data = load()
    actions = {"1": add_subject, "2": mark, "3": report, "4": delete}
    while True:
        print("\n1. Add subject  2. Mark class  3. Report  4. Delete  5. Exit")
        choice = input("> ").strip()
        if choice == "5":
            break
        if choice in actions:
            actions[choice](data)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
