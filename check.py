"""Checks your SQL.   python3 check.py [number] [--show]"""
import json
import os
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def run(sql):
    db = sqlite3.connect("file:" + os.path.join(HERE, "scans.db") + "?mode=ro", uri=True)
    try:
        return [list(r) for r in db.execute(sql).fetchall()]
    finally:
        db.close()


def same(a, b):
    if len(a) != len(b) or any(len(x) != len(y) for x, y in zip(a, b)):
        return False
    return all(abs(x - y) < 0.011 if isinstance(x, (int, float)) and isinstance(y, (int, float)) else x == y
               for r, s in zip(a, b) for x, y in zip(r, s))


def table(rows):
    for r in rows[:12]:
        print("   ", " | ".join(str(v) for v in r))


def main():
    if not os.path.exists(os.path.join(HERE, "scans.db")):
        sys.exit("No scans.db yet. Run: python3 make_data.py")
    with open(os.path.join(HERE, "expected.json"), encoding="utf-8") as f:
        expected = json.load(f)
    picked = [a.zfill(2) for a in sys.argv[1:] if a.isdigit()]
    for n in picked or sorted(expected):
        if n not in expected:
            print(f"There's no question {n}.")
            continue
        want = expected[n]
        if "--show" in sys.argv:
            print(f"Q{n} should give:")
            table(want)
            continue
        path = os.path.join(HERE, "answers", f"q{n}.sql")
        if not os.path.exists(path):
            print(f"Q{n}  not started")
            continue
        try:
            with open(path, encoding="utf-8") as f:
                got = run(f.read())
        except sqlite3.Error as e:
            print(f"Q{n}  SQL error: {e}")
            continue
        if same(got, want):
            print(f"Q{n}  right")
        elif sorted(map(str, got)) == sorted(map(str, want)):
            print(f"Q{n}  right rows, wrong order. Check ORDER BY.")
        elif len(got) != len(want):
            print(f"Q{n}  not yet: you have {len(got)} rows, it should be {len(want)}")
        else:
            print(f"Q{n}  not yet: right number of rows, different values")
        if picked:
            table(got)


if __name__ == "__main__":
    main()
