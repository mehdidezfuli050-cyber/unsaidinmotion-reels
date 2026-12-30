# python build_queue.py [first day YYYY-MM-DD] -> queue.json : 3 reels a day at US Eastern 09:00 / 13:00 / 20:00
import datetime as dt, json, sys
D = dt.date
BASE = "https://mehdidezfuli050-cyber.github.io/unsaidinmotion-reels"
start = D.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else D(2027, 1, 1)
# reels that show a date or a year percentage: they keep their own day (13:00 slot)
dated = {7: D(2027,1,31), 29: D(2027,2,22), 47: D(2027,3,31), 93: D(2027,4,10), 94: D(2027,4,15), 95: D(2027,4,30), 96: D(2027,5,31),
         97: D(2027,6,30), 43: D(2027,7,31), 44: D(2027,8,31), 45: D(2027,9,30), 46: D(2027,10,31), 98: D(2027,11,30), 99: D(2027,12,31)}
assert min(dated.values()) > start
free = [r for r in range(1, 100) if r not in dated]
fixed = {(d, 13): r for r, d in dated.items()}
def utc(d, h):  # US daylight saving 2027: 14 March to 7 November
    off = 4 if D(2027,3,14) <= d < D(2027,11,7) else 5
    return (dt.datetime(d.year, d.month, d.day, h) + dt.timedelta(hours=off)).strftime("%Y-%m-%dT%H:%M:00Z")
q, d = [], start
while free:
    for h in (9, 13, 20):
        r = fixed.pop((d, h), None) or (free.pop(0) if free else None)
        if r: q.append((d, h, r))
    d += dt.timedelta(1)
q += [(d_, h, r) for (d_, h), r in fixed.items()]
q.sort()
assert len(q) == 99 and len({r for *_, r in q}) == 99
out = [{"id": f"R{r:02d}", "publish_at_utc": utc(d, h), "us_eastern": f"{d} {h:02d}:00", "video_url": f"{BASE}/videos/R{r:02d}.mp4",
        "cover_url": f"{BASE}/covers/R{r:02d}.jpg", "caption": open(f"captions/R{r:02d}.txt", encoding="utf-8").read().strip(), "is_ai_generated": True} for d, h, r in q]
firsts = [x["caption"].splitlines()[0] for x in out]
assert len(set(firsts)) == 99, "two captions share a first line"
json.dump(out, open("queue.json", "w"), indent=1)
daily = [x for x in q if x[2] not in dated]
print(len(out), "reels; daily run", daily[0][0], "->", daily[-1][0], "; dated after that:", sum(x[0] > daily[-1][0] for x in q))
