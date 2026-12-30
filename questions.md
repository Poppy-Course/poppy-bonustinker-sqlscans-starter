# Ten questions

Write each answer in `answers/q01.sql`, `answers/q02.sql` and so on. Check them with `python3 check.py`.
Column names don't matter. Column order and row order do, so follow the "Return" line.

**1. How many visitors do we have?**
Return: one number.

**2. How many visitors came from each channel?**
Return: channel, visitors. Biggest first.

**3. How many visitors tapped scan at least once?**
Return: one number. Careful, some people tap twice.

**4. For each headline: visitors, how many tapped scan, and the tap rate as a percent.**
Return: headline, visitors, tapped, percent (rounded to 1 decimal). Best rate first. People who never tapped still count as visitors.

**5. The funnel (how many people reach each step). How many visitors reached page_view, scan_tap, camera_open, plant_scanned?**
Return: event, visitors. Most first. Only those four events.

**6. Which device gets refused the camera most?**
Of visitors who tapped scan, what percent had a camera_denied event? Return: device, tapped, denied, percent (1 decimal). Worst first.

**7. How much money did we keep?**
Return: one number. Refunded orders don't count.

**8. For each headline, how much money did we keep per visitor?** (Settled orders only.)
Return: headline, visitors, revenue, revenue per visitor (2 decimals). Best first. Visitors who bought nothing still count.

**9. Among people who scanned, how many plants did each person scan?**
Return: scans, people. From 1 scan up.

**10. For each week, how many new visitors, and how many of them scanned a plant?**
Return: week, visitors, scanned. Oldest first. For the week, use `strftime('%W', first_seen)`.
