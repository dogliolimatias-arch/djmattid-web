"""Lee el Google Calendar público de Matt ID y escribe dates.json con las próximas fechas."""
import json, urllib.request, datetime as dt
import icalendar, recurring_ical_events

CAL = "64bc306bc6bc4b76286ee980513999c5ef6dc82f6333aad4649beb6c416a74a1%40group.calendar.google.com"
URL = f"https://calendar.google.com/calendar/ical/{CAL}/public/basic.ics"

cal = icalendar.Calendar.from_ical(urllib.request.urlopen(URL, timeout=30).read())
today = dt.date.today()
out = []
for ev in recurring_ical_events.of(cal).between(today, today + dt.timedelta(days=200)):
    start = ev.get("DTSTART").dt
    day = start.date() if isinstance(start, dt.datetime) else start
    if day < today:
        continue
    title = str(ev.get("SUMMARY", "")).strip()
    parts = [p.strip() for p in title.replace("🔥", "").split("·") if p.strip()]
    # Formato del título: "DJ Matt ID · CLUB SHOW · 00:00–05:00 · Saona Ibiza"
    kind = parts[1] if len(parts) > 1 else title
    hours = next((p for p in parts if any(c.isdigit() for c in p) and ":" in p), "")
    venue = str(ev.get("LOCATION", "")).strip() or (parts[-1] if len(parts) > 2 else "")
    out.append({"iso": day.isoformat(), "kind": kind, "hours": hours, "venue": venue})
out.sort(key=lambda d: d["iso"])
with open("dates.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(len(out), "fechas")
