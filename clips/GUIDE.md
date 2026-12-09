# Writing the clips

Project root: `c:\Users\garib\OneDrive\Bureau\video_spec`. Read, in order:
1. `docs/superpowers/specs/2026-12-08-videos-cas-utilisation-design.md` (approved design)
2. `clips/base.py` (your toolkit: read all docstrings) and `clips/ref.py` (examples); `scenes/kit.py` for icons (person, envelope, lock, flag, coin, star, pin, qr, check, cross, pill).
3. Your brief(s) `briefs/<LOT>.md`: the spec of every use case you own. Read every case fully.

Write `clips/<lot>.py` (lower case, e.g. `clips/l3.py`): `from base import *`, then one class per use case in brief order, `class UC_RAM_01(Clip)` with `uc, titre, api` and `story(self)`. One class per case, none skipped, none merged.

Render and check: `.venv/Scripts/python clips/make.py L3 [UC-RAM-01 ...]` (about 5 s per clip). It prints errors (ClipError = a layout rule broken: fix your clip) and ManimGX's layout problems, and writes a contact sheet `build/r/UC-RAM-01.png`. **Look at every contact sheet with Read** and fix what is crowded, overlapping, blank, unclear or wrong.

## Rules
- The viewer finds the spec boring and wants to SEE the data. Little text, lots of space. Two blocks side by side at most.
- Story order: who, does what (opening image includes the precondition/trigger when it matters), what changes in which table, what follows (mail, notification, audit log), then the MAIN refusal as a red bounce (`cap(...,"X")` + `refuse`). Not minor exceptions. Who is blocked, and limits (15 min, 5 tries), only when they change the outcome.
- Captions in correct French, 8 words max (fewer is better), with active verbs and the actor as subject: « Léa supprime son compte ». Inclusive where the spec is. If nobody acts, the data is the subject: « Le code expire ». Don't start with nouns such as "Création de".
- Cast: Léa bénévole, Sam référent·e, Rose commerçante, Alex admin ("Alex ★" = super admin). Admin uses `device("web")`, others `device("phone")`. A purely automatic case has no actor: use `icon(clock())` etc. Set role= when the case needs another one.
- Follow the functional steps and business rules (RG) of the brief. If they disagree with the API table, the functional text wins; if steps and RG disagree, RG wins. Never invent a behaviour the brief does not contain. Invented example data (names, weights) is fine.
- `api` = the main write operation from the brief ("POST /brigades"), or the main GET if read-only. Where a case should have one and the brief has none: "opération à définir". Purely device-side: "". Never the long path if it overflows: keep the real path, choose the main one.
- Table names must be exact MLD names (checked). Column headings: short plain French.
- Colours/op: C created, R read, U modified, D deleted, X refused. "Supprimé" logically (status change) is U unless the row truly goes.
- Duration 10-25 s; read-only cases 7-14 s. A complex case can reach 30 s.
- Vary: clips must not all look the same. The basic cases use the patterns; cases with a story deserve custom animation (map with pins, a draw wheel, a QR scan, chat bubbles, a calendar, a countdown, a counter that climbs, a person leaving a group...). Keep the result inside |x|<=6.1 and y in [-2.35, 2.35]; animate freely with manimgx (Manim CE API, `m.`). Text at least size 26. Use `T(...)` for text.
- Only `cap()` writes sentences. No paragraph on screen. After each change leave at least half a second (the helpers do).
- Offline (`self.offline(...)`, SQLite queue) only where your task message lists it. Signature in base.py; adapt with your own code if the helper doesn't fit. If it doesn't suit, caption "U" after "Le réseau revient" may be followed by your own cap inside apply().
- `slide(d, "L", actor)` moves the device left and frees the right side for a table: the usual way to show data leaving a screen. `wipe()` starts a new screen.

## Boundaries
Only create/edit your own `clips/<lot>.py` and `clips/contradictions_<LOT>.md`. Do not edit base.py, make.py, kit.py or anyone's files; put local helpers in your file. Other writers are working at the same time. Do not delete anything, do not touch `../cmc-archi`, don't use the web. Don't use --final.

`clips/contradictions_<LOT>.md`: one French bullet per real contradiction or gap found in the spec: `- **UC-XXX-NN** : …` (what, where, what the clip shows).

Done when every class renders, no ManimGX layout problem remains at rest (a tap dot or a moving token crossing text is acceptable), and you've looked at every sheet. Final report: 10 lines max: clip count, known weak spots, anything in base.py that is buggy.
