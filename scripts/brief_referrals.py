#!/usr/bin/env python3
"""Weekly Money Brief share program: count real sign-ups per reader.

Run every week before the Friday Brief, on a fresh Kit subscriber export (CSV):

    python3 scripts/brief_referrals.py kit-export.csv [out.csv]

Reads the Kit custom fields ref_code, referred_by and referrals (columns may be
named "ref_code" or "Ref code" etc.). Prints, and writes to out.csv when given:
  - every reader with at least one counted friend: email, code, new count, tier
  - "NEW TIER" rows: readers who passed 1, 3 or 10 since the last count
    (their old "referrals" field is lower). Email them their template.
  - readers with no ref_code yet (for example, signed up on Kit's own page):
    set their ref_code field to the code shown.
Then copy the new counts into each reader's "referrals" field in Kit.

Counting rules (match cuccioandco.com/share):
  - only confirmed, active subscribers count (rows with a status column other
    than active/confirmed are skipped)
  - your own code never counts; the referrer must be an active subscriber
  - repeat addresses count once (Gmail dots and +tags are folded together)

The code math is the same as /ref.js. Never commit an export: it holds emails.
"""
import csv
import re
import sys

TIERS = [(10, "Everything Bundle"), (3, "Business Money Kit"), (1, "Year-End Close-Out Kit")]


def _imul(a, b):
    return ((a & 0xFFFFFFFF) * (b & 0xFFFFFFFF)) & 0xFFFFFFFF


def _cyrb53(text, seed=7):
    h1 = (0xDEADBEEF ^ seed) & 0xFFFFFFFF
    h2 = (0x41C6CE57 ^ seed) & 0xFFFFFFFF
    units = text.encode("utf-16-le")
    for i in range(0, len(units), 2):
        c = units[i] | (units[i + 1] << 8)
        h1 = _imul(h1 ^ c, 2654435761)
        h2 = _imul(h2 ^ c, 1597334677)
    h1 = _imul(h1 ^ (h1 >> 16), 2246822507)
    h1 ^= _imul(h2 ^ (h2 >> 13), 3266489909)
    h2 = _imul(h2 ^ (h2 >> 16), 2246822507)
    h2 ^= _imul(h1 ^ (h1 >> 13), 3266489909)
    return 4294967296 * (2097151 & h2) + (h1 & 0xFFFFFFFF)


def _b36(n):
    d = "0123456789abcdefghijklmnopqrstuvwxyz"
    s = ""
    while n:
        n, r = divmod(n, 36)
        s = d[r] + s
    return s or "0"


def code(email):
    email = (email or "").strip().lower()
    if not re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", email):
        return ""
    return ("00000000" + _b36(_cyrb53("cc-brief:" + email)))[-8:]


def fold(email):
    user, _, dom = email.strip().lower().partition("@")
    user = user.split("+")[0]
    if dom in ("gmail.com", "googlemail.com"):
        user, dom = user.replace(".", ""), "gmail.com"
    return user + "@" + dom


def tier(n):
    for need, name in TIERS:
        if n >= need:
            return need, name
    return 0, ""


def col(header, *names):
    norm = {re.sub(r"[^a-z]", "", h.lower()): h for h in header}
    for n in names:
        if n in norm:
            return norm[n]
    return None


def main(path, out=None):
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8-sig")))
    if not rows:
        print("Export is empty.")
        return
    h = list(rows[0].keys())
    c_email = col(h, "email", "emailaddress")
    c_status = col(h, "status", "state", "subscriberstate")
    c_by = col(h, "referredby", "fieldsreferredby")
    c_mine = col(h, "refcode", "fieldsrefcode")
    c_old = col(h, "referrals", "fieldsreferrals")
    if not c_email or not c_by:
        sys.exit("Need columns for email and referred_by. Found: " + ", ".join(h))

    active = []
    for r in rows:
        st = (r.get(c_status) or "active").strip().lower() if c_status else "active"
        if st in ("active", "confirmed", "subscribed") and r.get(c_email):
            active.append(r)

    by_code = {code(r[c_email]): r for r in active}
    friends = {}
    for r in active:
        ref = (r.get(c_by) or "").strip().lower()
        me = code(r[c_email])
        if ref and ref != me and ref in by_code:
            friends.setdefault(ref, set()).add(fold(r[c_email]))

    report = []
    for c, r in by_code.items():
        n = len(friends.get(c, ()))
        old = int(re.sub(r"\D", "", (r.get(c_old) or "") if c_old else "") or 0)
        t, name = tier(n)
        new_tier = t > tier(old)[0]
        missing = c_mine and (r.get(c_mine) or "").strip().lower() != c
        if n or new_tier or missing:
            report.append({"email": r[c_email].strip(), "ref_code": c, "old_referrals": old, "referrals": n,
                           "tier": name, "action": ("NEW TIER: send " + name) if new_tier else
                           ("set ref_code" if missing else "")})
    report.sort(key=lambda x: (-x["referrals"], x["email"]))
    for x in report:
        print(f'{x["email"]:<40} {x["ref_code"]}  {x["old_referrals"]:>3} -> {x["referrals"]:<3} {x["action"]}')
    print(f"{len(active)} active readers, {sum(len(v) for v in friends.values())} counted friends.")
    if out:
        with open(out, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(report[0].keys()) if report else ["email"])
            w.writeheader()
            w.writerows(report)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--code":
        print(code(sys.argv[2]))
    else:
        main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
