"""Cold email formula for any sales team — make.fun entry point.

Emits a single reusable cold-email formula to /output/entry.txt.
The formula covers subject options, a personalised opener, a single
ask, two follow-ups, a worked example and a numeric send gate.
Pure standard library, deterministic output, no network access.
"""

from pathlib import Path

FORMULA = """COLD EMAIL FORMULA
SUBJECTS (pick 1):
1) [Name] — 1 idea for [Company]
2) [Trigger] at [Company]?
3) How [Peer] fixed [Pain] in [Days]d
4) Worth 12 min, [Name]?
OPENER: Saw [Company] [Trigger: hired 3 AEs / opened Austin hub]. Most [Role]s lose [X] hrs/wk to [Pain] — same for you?
PROOF: [Segment] get [Outcome], no [OldWay]. [Peer]: [Before]->[After] in [Days]d.
ASK (one only): 12 min Tue 09:30 or Wed 13:00 [TZ]? YES: 3-slide teardown. NO: I close it out.
+3d: [Name], bump — [Peer] cut [Pain] [X]%. Want [Company]'s 2-min version?
+8d: Close your file, [Name]? [Pain] handled? I stop. If not, reply SEND.
EXAMPLE: "Maya — 1 idea for Northwind" Saw Northwind opened Austin hub Mar 3. Ops leads lose 6 hrs/wk to late deliveries — same for you? FleetCo: 18%->7% late in 42d.
GATE (all pass): subject <=38 chars; body <=85 words; 0 links #1; 1 ask; grade <=6; no FREE/guarantee/act now/!!!; brackets filled; names right; Tue-Thu 08-10 local. Delete in 3s? Rewrite line 1.
"""


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FORMULA, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
