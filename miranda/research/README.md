# TheMirandaWarning research database

The permanent competitor research behind the reusable guides in `.claude/skills/miranda-bodycam/references/` (channels, playbook, editing, narration, identity).

## Contents
| Path | What |
|---|---|
| `db/uploads_2026-12-24.psv` | 215 public uploads (7 channels): id, date, views, likes, duration, title. Source: vidninja channel uploads (metadata). |
| `db/scores_2026-12-24.csv` | Channel-relative scores computed by `tools/score.py`. |
| `db/watched.csv` | One row per watched video (34): tier, case type, format, VO share, longest no-VO stretch, opening, tools, ending, avoid notes. |
| `watches/<id>.md` | Per-video notes: opening shot log, structure, VO quotes with times, visual tools, audio, ending, branding, plus a NOTE (inference). |
| `watches/PROMPT.txt` | The identical brief given to every machine viewing. |
| `watches/jobs.csv` | vidIQ job ids, for audit. |
| `tools/score.py` | `python3 tools/score.py db/uploads_<date>.psv <date> > db/scores_<date>.csv` |

## Method
- **Score** = views ÷ median views of the same channel's long uploads (>60 s) aged ≥7 days, excluding the video itself. Videos younger than 7 days are flagged; channels with fewer than 5 peers are unranked. Ratios are approximate because peer ages differ.
- **Sample:** 34 watched. 13 outliers (≥3×), 6 above median, 6 average, 2 below, 2 low, 2 young, and 2 of our own plus 1 JCS format contrast. Spread across 10 case types.
- **Viewing:** vidIQ `video_watch` (AI machine viewing, 25 credits each). It is **not a human viewing.** Timestamps are approximate, and VO share is the viewer's estimate. Some outputs mislabel officer speech as VO or give conflicting times; these are flagged in the notes. Direct YouTube access is blocked in this environment.
- **Not done:** timed transcripts. The viewer's verbatim VO quotes covered the narration guide's needs, so the ~50 planned transcript credits were not spent. No retention data (requires owner analytics).

## Refreshing
Re-pull uploads with a new date, re-run score.py, watch new candidates with PROMPT.txt, add rows to watched.csv, and amend the guides only where new evidence changes a conclusion. Note the date of each change.
