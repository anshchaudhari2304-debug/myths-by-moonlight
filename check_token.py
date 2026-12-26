import os, json, urllib.request, urllib.error
ig = os.environ.get("IG_USER_ID", ""); tok = os.environ.get("IG_TOKEN", "")
print("IG_USER_ID set:", bool(ig), "| IG_TOKEN set:", bool(tok), "| token length:", len(tok))
for host in ("graph.instagram.com", "graph.facebook.com"):
    url = f"https://{host}/v21.0/{ig}?fields=username,account_type&access_token={tok}"
    try:
        print(host, "OK:", urllib.request.urlopen(url).read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode().replace(tok, "***") if tok else e.read().decode()
        print(host, "ERR", e.code, body[:300])
