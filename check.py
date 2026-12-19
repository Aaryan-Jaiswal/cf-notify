import json, os, time, urllib.request

TOPIC = os.environ["NTFY_TOPIC"]
WINDOWS = [1440, 60, 10]   # minutes before start
GAP = 10                   # tolerance for delayed runs

req = urllib.request.Request(
    "https://codeforces.com/api/contest.list",
    headers={"User-Agent": "Mozilla/5.0"})
data = json.load(urllib.request.urlopen(req))
now = time.time()

for c in data["result"]:
    if c["phase"] != "BEFORE":
        continue
    mins = (c["startTimeSeconds"] - now) / 60
    for w in WINDOWS:
        if w - GAP < mins <= w:
            msg = f'{c["name"]} starts in about {round(mins)} min.'
            n = urllib.request.Request(
                f"https://ntfy.sh/{TOPIC}", data=msg.encode(),
                headers={"Title": "Codeforces contest",
                         "Click": "https://codeforces.com/contests"})
            urllib.request.urlopen(n)
