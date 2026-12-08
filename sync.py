"""Dr.Tech Ancenis - copie horaire du stock de l'ERP vers stock.json.

Lit le catalogue et les reservations de la boutique sur allorepairgestion.fr,
retire les donnees sensibles (IMEI, noms des clients), puis ecrit stock.json.
Ce fichier est public : la page Boutique du site le lit.
"""
import hashlib
import json
import os
import sys
import time
import urllib.request

SHOP = "3bc9e736-6e11-4106-9291-bacc4a875360"
BASE = "https://allorepairgestion.fr"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stock.json")
# Secret GitHub "STOCK_SALT" : sert a transformer l'IMEI en identifiant non reversible.
SALT = os.environ.get("STOCK_SALT") or "drtech-ancenis"
# Si le stock n'a pas bouge, on reecrit quand meme l'heure de verification toutes les 55 min,
# pour que la page affiche une heure de controle juste (et que GitHub garde la tache active).
KEEPALIVE_MS = 55 * 60 * 1000


def get(path):
    url = f"{BASE}/{path}shop={SHOP}&t={int(time.time() * 1000)}"
    req = urllib.request.Request(url, headers={"User-Agent": "drtech-stock-sync/1.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def anon(imei):
    imei = str(imei or "")
    return hashlib.sha256((SALT + imei).encode()).hexdigest()[:12], imei[-5:]


def clean_slides(slides):
    out = []
    for s in slides or []:
        s = dict(s)
        vs = []
        for v in s.get("variants") or []:
            v = dict(v)
            v["id"], v["ref"] = anon(v.pop("imei", ""))
            vs.append(v)
        s["variants"] = vs
        out.append(s)
    return out


def clean_resas(data):
    items = data if isinstance(data, list) else (data.get("resas") if isinstance(data, dict) and isinstance(data.get("resas"), list) else list((data or {}).values()))
    keep = []
    for r in items:
        if isinstance(r, dict) and r.get("slideKey"):
            # on ne garde que de quoi savoir qu'un modele est reserve : jamais le client
            keep.append({"slideKey": r["slideKey"], "status": r.get("status"), "expiresAt": r.get("expiresAt")})
    return keep


def main():
    cat = get("get-catalog.php?")
    if not isinstance(cat, dict) or "slides" not in cat:
        sys.exit("Reponse inattendue du catalogue : rien n'est modifie.")
    try:
        resas = clean_resas(get("get-resas.php?"))
    except Exception as e:  # les reservations sont un bonus : on continue sans
        print("Reservations indisponibles :", e)
        resas = []
    now = int(time.time() * 1000)
    new = {"slides": clean_slides(cat["slides"]), "updatedAt": cat.get("updatedAt"), "resas": resas}

    old = {}
    try:
        with open(OUT, encoding="utf-8-sig") as f:
            old = json.load(f)
    except (OSError, ValueError):
        old = {}
    old_checked = old.pop("checkedAt", 0)
    if old == new and now - old_checked < KEEPALIVE_MS:
        print(f"Stock inchange ({len(new['slides'])} modeles).")
        return
    new["checkedAt"] = now
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(new, f, ensure_ascii=False, separators=(",", ":"))
    print(f"stock.json mis a jour : {len(new['slides'])} modeles, {len(resas)} reservation(s).")


if __name__ == "__main__":
    main()
