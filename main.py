"""Write the First 1000 Playbook plan to $MAKEFUN_OUTPUT_DIR/entry.txt.

The plan text is embedded below. No network access, no API calls.
Only writes inside the output directory given by MAKEFUN_OUTPUT_DIR.
"""

import os
import stat

PLAN = (
    "Missed-call text-back for dental clinics. The agent builds a demo "
    "texting every missed call a booking link, then finds 200 clinics in "
    "one city with no booking online. It emails each clinic personally, "
    "follows up, books demos; you close. Owners pay $250 setup per clinic: "
    "one saved appointment is worth more; they miss several a week. Start "
    "cost: about $15 for a Twilio number; rest free. Send 200 emails. "
    "10% reply: 20. Half book a call: 10. 4 of 10 buy the $250 setup: "
    "$1000. If only 5% reply, email 400 instead: 20 replies, 10 calls, 4 "
    "buy, still $1000. Paid by card via payment "
    "link before install; cash lands that week. Day 1: build demo, list "
    "200 clinics. Days 2-3: first 100 emails. Day 4: other 100 emails, "
    "follow-up, first calls. Days 5-6: demos, closing. Day 7: install, "
    "bill. Start today: pick one city, list the first 50 with no booking."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAN)
    os.chmod(path, 0o644)
    print("Wrote %s (%d characters)" % (path, len(PLAN)))
    mode = stat.S_IMODE(os.stat(path).st_mode)
    print("Mode: %04o" % mode)


if __name__ == "__main__":
    main()
