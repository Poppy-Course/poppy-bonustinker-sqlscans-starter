"""Builds scans.db: made-up visitors, shaped like a small camera app's funnel.   python3 make_data.py"""
import os
import random
import sqlite3
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
rnd = random.Random(110)


def pick(options):
    """options: [(value, share), ...] with shares adding up to 1"""
    roll, total = rnd.random(), 0
    for value, share in options:
        total += share
        if roll < total:
            return value
    return options[-1][0]


def build(path=os.path.join(HERE, "scans.db")):
    if os.path.exists(path):
        os.remove(path)
    db = sqlite3.connect(path)
    db.executescript("""
        CREATE TABLE visitors (visitor_id INTEGER PRIMARY KEY, first_seen TEXT, device TEXT, channel TEXT, headline TEXT);
        CREATE TABLE events   (event_id INTEGER PRIMARY KEY, visitor_id INTEGER, event TEXT, ts TEXT);
        CREATE TABLE orders   (order_id INTEGER PRIMARY KEY, visitor_id INTEGER, pack TEXT, amount REAL, status TEXT, ts TEXT);
    """)
    tap_rate = {"monsters": 0.10, "yellow leaves": 0.27, "no subscription": 0.55}
    start = datetime(2026, 11, 1)
    for vid in range(1, 601):
        first = start + timedelta(minutes=int(rnd.random() * 28 * 24 * 60))
        device = pick([("iphone", 0.55), ("android", 0.30), ("desktop", 0.15)])
        channel = pick([("ads", 0.6), ("social", 0.25), ("search", 0.15)])
        headline = pick([("monsters", 0.4), ("yellow leaves", 0.35), ("no subscription", 0.25)])
        db.execute("INSERT INTO visitors VALUES (?,?,?,?,?)", (vid, first.isoformat(" "), device, channel, headline))
        clock = first

        def log(event, seconds):
            nonlocal clock
            clock += timedelta(seconds=seconds)
            db.execute("INSERT INTO events (visitor_id, event, ts) VALUES (?,?,?)", (vid, event, clock.isoformat(" ")))

        log("page_view", 0)
        if rnd.random() >= tap_rate[headline]:
            continue
        log("scan_tap", 5 + int(rnd.random() * 30))
        if rnd.random() < 0.35:
            log("scan_tap", 3)  # people tap twice
        if rnd.random() < (0.45 if device == "android" else 0.15):
            log("camera_denied", 4)
            continue
        log("camera_open", 4)
        if rnd.random() < 0.18:
            continue  # looked around and left
        for _ in range(1 + int(rnd.random() * 3)):
            log("plant_scanned", 15 + int(rnd.random() * 40))
        if rnd.random() < 0.28:
            pack, amount = pick([(("starter", 9.0), 0.6), (("squad", 19.0), 0.4)])
            status = "refunded" if rnd.random() < 0.2 else "settled"
            clock += timedelta(seconds=60)
            db.execute("INSERT INTO orders (visitor_id, pack, amount, status, ts) VALUES (?,?,?,?,?)", (vid, pack, amount, status, clock.isoformat(" ")))
    db.commit()
    db.close()


if __name__ == "__main__":
    build()
    print("Built scans.db")
