"""Cold Email Formula Any Sales Team Can Send - make.fun entry.

Writes one reusable cold-email formula (at most 1000 characters) to
/output/entry.txt: subject variants, a personalized opener template,
a one-ask call to action, two follow-ups, a filled example and a
numeric send gate. Deterministic, no network, no subprocess.
"""

import os

ENTRY = """COLD EMAIL FORMULA
SUBJECTS (pick 1):
1. [Name], quick idea for [Company]
2. [Trigger] at [Company]?
3. How [Peer] cut [Pain] [X]%?
4. 15 min on [Pain]?
OPENER: Saw [Company]'s [Trigger]. [Role]s say [Pain] eats [X] hrs/wk - true for you?
BODY: [Product]: [Outcome] for [Segment], no [Old way]. [Peer]: [Before]->[After] in [Time]; [Tool]-ready in [Setup].
CTA: 15 min Thu 10:00 or Fri 14:00 [TZ]? YES: invite + teardown. NO: I close the loop.
+3d: [Name], bumping this: [Peer] saved [X] hrs/wk on [Pain]. Want [Company]'s 2-min teardown?
+7d: Close your file, [Name]? [Pain] handled? I stop. If not, reply SEND.
FILLED: "Maya, quick idea for Northwind" - Saw Northwind opened Austin hub Mar 3; ops leads: late deliveries eat 6 hrs/wk. True for you? FleetCo: 18%->7% late in 6 wks.
GATE (all pass or no send): subject 41 max; body 90 words; 0 links #1; 1 CTA; grade 6 max; no FREE/guarantee/act now/!!!; slots filled; names right; Tue-Thu 8-10am local. Would you delete it? Rewrite line 1.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
