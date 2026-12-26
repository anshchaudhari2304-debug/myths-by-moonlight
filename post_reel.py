import os, csv, sys, time, datetime, json, urllib.request, urllib.parse
IG_ID = os.environ["IG_USER_ID"]; TOKEN = os.environ["IG_TOKEN"]
REPO = os.environ.get("GITHUB_REPOSITORY", "anshchaudhari2304-debug/myths-by-moonlight")
API = "https://graph.facebook.com/v21.0"
def call(url, data=None):
    d = urllib.parse.urlencode(data).encode() if data else None
    with urllib.request.urlopen(urllib.request.Request(url, data=d)) as r:
        return json.load(r)
ist = datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)
today = os.environ.get("POST_DATE", ist.strftime("%Y-%m-%d"))
done = set(open("posted.txt").read().split("\n")) if os.path.exists("posted.txt") else set()
rows = [r for r in csv.DictReader(open("reels/schedule.csv", encoding="utf-8")) if r["date"] == today and r.get("approved", "").lower() == "yes" and (today + "|" + r["file"]) not in done]
if not rows: print("Aaj koi approved reel nahi:", today); sys.exit(0)
for r in rows:
    url = f"https://raw.githubusercontent.com/{REPO}/main/reels/{r['file']}"
    c = call(f"{API}/{IG_ID}/media", {"media_type": "REELS", "video_url": url, "caption": r["caption"], "access_token": TOKEN})
    cid = c["id"]
    for _ in range(40):
        s = call(f"{API}/{cid}?fields=status_code&access_token={TOKEN}")
        if s.get("status_code") == "FINISHED": break
        if s.get("status_code") == "ERROR": sys.exit("Instagram error: " + str(s))
        time.sleep(15)
    p = call(f"{API}/{IG_ID}/media_publish", {"creation_id": cid, "access_token": TOKEN})
    print("Posted", r["file"], p)
    open("posted.txt", "a").write(today + "|" + r["file"] + "\n")
