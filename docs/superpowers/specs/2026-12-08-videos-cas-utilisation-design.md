# 146 use-case clips and nine lot videos: design

Status: awaiting approval.

## Why
The technical specification (`spec/spec.xlsx`, v1.2) is boring to read. The videos let people *see* who does what and what happens to the data in the Clean My Calanques app. The sheet stays the reference for exact fields and types.

## Goals
- One clip per use case: 146 clips, none condensed.
- One video per lot: nine videos, made by joining that lot's clips.
- Little text, plenty of space, readable at a glance.
- Captions use a verb when someone acts.

## Non-goals
Column-by-column tables, SQL types, field validation, request/response fields, HTTP codes, minor exceptions, real screen designs, sound or narration.

## It fails if
A viewer must pause to read, the screen is crowded, clips all look the same, or a clip contradicts the functional spec.

## Approaches
1. One template for all: fast, but monotonous.
2. Each clip from scratch: varied, but slow, and the visual rules drift.
3. **Chosen by the user:** shared patterns (create, modify, look up, export, refuse) plus custom animations for the cases with a story.

## Decided by the user
- Both clips and lot videos.
- All 146 cases; captions with verbs.
- Offline cases show the app's SQLite queue between phone and server. Test clip judged "perfect".
- "Add margin and space": readability comes first.
- Show everything marked below.

## What each clip shows
| Information | How |
|---|---|
| Who acts and what they do | The actor, then the screen they use |
| Precondition and trigger | The opening image |
| What changes in the base | The rows and cells that change |
| Main refusal (exception) | Red bounce, with its reason |
| Who is blocked | When it matters |
| Mails, notifications, audit log | Envelope, bell, log cube |
| Limits (15 min, 5 tries) | Only when they change the outcome |
| API operation | Small, under the title |
| Links between tables | A line, when one action touches several tables |

Order: who, does what, what changes, what follows.

## Layout rules (apply to every clip)
Frame is 14.2 x 8 units.
- Side margins 1 unit; nothing beyond x = ±6.1.
- Header at the top, caption at the bottom, at least 0.4 unit clear between them and the content.
- At most two blocks side by side (a person and a screen, or two tables). More means a new screen: clear, then show.
- At most two tables on screen, three rows and three columns each.
- Text: caption 40, cells about 32, smallest 26 (the API operation may be 22).
- One short caption at a time, eight words at most. The old one leaves before the new one arrives.
- Only the current operation badge is shown (created, read, modified, deleted), not a four-item legend.
- Each caption stays at least 1.5 s; half a second of stillness after each change.
- Nothing covers text except while moving.

## Language
French, inclusive where the spec is. Active verbs: « Léa supprime son compte ». If nobody acts, the data is the subject: « Le code expire ».
Colours: green created, blue read, amber modified, red deleted, purple SQLite.

## Calls made on the user's behalf
Already shown to the user without objection:
- Cast: Léa (bénévole), Sam (référent), Rose (commerçante), Alex (admin), "le système". "Super admin" when the spec requires one.
- Read-only cases: data goes to the screen, nothing changes, shorter clip.
- UC-BKO-05 ("sans objet") and UC-BKO-28 (V2): 3-second card.
- UC-BKO-13 and UC-BKO-14 reuse the L6 animation from the admin's side.
- SQLite step on the 14 endpoint files that carry an idempotency key, except draw tickets. UC-RAM-09 shows a late refusal.

New:
- Where sources disagree, the functional spec (steps and business rules, RG) wins over the operations table and the contract; this is the project's own rule (`cmc-archi/docs/tmp/decisions-ouvertes.md`). ADRs settle only the technical how (offline queue, sessions). Example: in UC-RAM-09 any volunteer may register, member or not (RG-RAM-34), although the contract refuses non-members.
- Contradictions are listed in `contradictions.md`, with nothing on screen, since clips follow the functional spec. If the spec's own steps and rules disagree, the RG wins.
- Where the API operation is missing (e.g. creating a ticket), show the scenario and write « opération à définir » in place of the API line.
- Files: `videos/clips/UC-CPT-01.mp4`; lot videos keep their names in `videos/` and replace the current ones, with a title card per lot. Cases follow the sheet's order.

## Constraints
ManimGX 0.1.1, Python 3.14, Windows, 1080p60, silent. `cmc-archi` and the Google Sheet are read-only. `scenes/kit.py` is the base; `spike/` is throwaway and only a visual reference.
Estimated total 40 to 50 minutes; L8 about 18.

## Done when
- 146 clips and nine lot videos exist and play; a check against the sheet's IDs finds none missing.
- Every table named exists in the MLD (`cmc-archi/docs/mcd/V2.txt`), apart from the SQLite queue.
- ManimGX's layout check reports no overlap at rest, and every clip has been looked at.

## Left to the builder
Code structure, example data, which cases get custom animation, order of work, how clips are joined.
