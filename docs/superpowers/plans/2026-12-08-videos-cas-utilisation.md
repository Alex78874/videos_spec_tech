# 146 clips: plan

**Spec:** `docs/superpowers/specs/2026-12-08-videos-cas-utilisation-design.md`

1. Shared base `clips/base.py` (layout + automatic checks), render tool `clips/make.py`, reference clips `clips/ref.py`, per-lot briefs `briefs/*.md` generated from the sheet.
2. Nine parallel writers, each owning its files only: L1 · L2+L9 · L3 · L4 · L5+L7 · L6 · L8a · L8b · L8c. One class per use case, `class UC_XXX_NN(Clip)`, in sheet order. Contradictions in `clips/contradictions_<lot>.md`.
3. Review of every contact sheet; fixes.
4. Final 1080p60 renders to `videos/clips/`; title cards; join into `videos/L*.mp4`; merge `contradictions.md`.
5. Verify: 146 IDs vs the sheet, all files decode, lot durations equal the sum of their clips.
