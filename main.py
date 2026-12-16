"""Cold Email Formula Any Sales Team Can Send - make.fun entry.

Writes one reusable cold-email formula (at most 1000 characters) to
/output/entry.txt: subject variants, a personalized opener template,
a one-ask call to action, two follow-ups, a filled example and a
numeric send gate. Deterministic, no network, no subprocess.
"""

import os

ENTRY = """COLD EMAIL FORMULA - fill 6 slots, send in 2 min
SLOTS: [Name] [Company] [Trigger] [Pain] [Peer+Result] [Tool]
SUBJECT (pick 1, max 41 chars):
1. [Name], quick idea for [Company]
2. [Trigger] at [Company] - one idea
3. How [Peer] cut [Pain] [X]%?
4. 15 min on [Pain]?
OPENER: Saw [Trigger] at [Company] - congrats. Most [Role]s say [Pain] eats [X] hrs/week; true for your team?
BODY: We help [Segment] get [Outcome] without [Old way]. [Peer] went [Before] to [After] in [Time]. Plugs into [Tool]; live in [Setup].
CTA: Open to 15 min Thu 10:00 or Fri 14:00 [TZ]? Reply YES for invite + 1-page teardown. Reply NO and I close the loop.
FOLLOW-UP +3d: [Name], floating this up: [Peer] saved [X] hrs/week on [Pain]. Want the 2-min teardown for [Company]?
+7d breakup: Should I close your file, [Name]? If [Pain] is handled I stop here; if not, reply SEND.
FILLED: "Maya, quick idea for Northwind" / Saw Northwind opened its Austin hub Mar 3 - congrats. Most ops leads say late deliveries eat 6 hrs/week; true for your team? FleetCo cut late deliveries 18% to 7% in 6 weeks.
SEND GATE - all must pass or do not send: subject 41 chars max; body 90 words max; 0 links in email 1; exactly 1 CTA; reading grade 6 or below; no FREE, guarantee, act now or !!!; every [slot] replaced; name and company spelled right; send Tue-Thu 8-10am prospect time. Self-test: read aloud - if you would delete it, rewrite line 1.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
