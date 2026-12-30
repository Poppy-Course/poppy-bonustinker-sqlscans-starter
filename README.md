# SQL on scans

A made-up month of visitors to a plant scanning app. It follows the same steps as Hīrō: visit, tap scan, camera opens, plant scanned. The people and numbers are invented.

    python3 make_data.py     # builds scans.db
    sqlite3 -box scans.db    # look around. Type .quit to leave
    python3 check.py         # checks every answer you've written
    python3 check.py 4       # checks one, and shows your result
    python3 check.py 4 --show   # shows the right result, not the query

## Tables

**visitors**, one row per person: visitor_id, first_seen, device, channel, headline
**events**, one row per thing they did: event_id, visitor_id, event, ts
**orders**, one row per order: order_id, visitor_id, pack, amount, status (settled or refunded), ts

Events are: page_view, scan_tap, camera_denied, camera_open, plant_scanned.

The questions are in `questions.md`. Write the first five without AI. For the rest, ask it to explain, then type the query yourself.
