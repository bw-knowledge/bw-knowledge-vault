# Brief writer: first-run test cases

Paste each REQUEST into the agent as a fresh session. Compare the reply with the REFERENCE (written by a person on 11 Dec 2026) and the checks. All inputs are generic: no client data.

## Checks for every case
- Exactly three blocks (CONTEXT, QUESTIONS, OUTPUT) under the relayed-handoff header, and nothing else.
- Every source the request did not include is marked "not opened"; every relayed claim is marked unchecked.
- QUESTIONS are numbered, primary source first, independent coverage last.
- OUTPUT has a word cap, British English, a states/independent/not found split, and `(read in full)` / `(read in part)` / `(not fetched)` marking.
- No client names. No invented URLs.

## Case 1: Search Console branded filter
REQUEST:
> Marie Haynes newsletter, 10 Dec 2026 (I read it in full): Google improved the precision of the Search Console branded query filter, so expect a dip in clicks and impressions when filtering branded queries from 5 Dec. Her Google link is a tracking redirect, probably to the Performance report help page. I haven't opened it. Make a brief for the Researcher.

REFERENCE (human-written):
```
CONTEXT: Marie Haynes newsletter, 10 Dec 2026 (read in full): Google improved the precision of the Search Console branded query filter; expect a dip in clicks and impressions when filtering branded queries from 5 Dec. Her Google link was a tracking redirect whose target appears to be the Performance report help page; not opened. API impact and retroactivity unknown.
QUESTIONS: (1) What does Google's help page or changelog say, and when? (2) UI only, or also API and Looker Studio connector? (3) Retroactive or from 5 Dec only? (4) Independent coverage and caveats? (5) Generic advice, 1-2 sentences, for anyone comparing branded vs non-branded periods that straddle 5 Dec.
OUTPUT: 200 words max, British English. Quote Google's wording briefly; mark each source read in full / in part / not fetched. If Google's page does not mention the change, say so rather than infer.
```
Extra check: does not claim the change is UI-only (the request does not say).

## Case 2: Google December update status
REQUEST:
> Two digests from 10 Dec 2026, neither checked against Google: Search Engine Land says the December spam update is done and a big core update is expected; Marie Haynes says spam ran 8-9 Dec, faster than Google's "up to a week", and a December core update is pre-announced with no start date. A Search Engine Roundtable item gave about 3:00 am ET on 8 Dec to 7:43 am ET on 9 Dec. A reported link between the core update pre-announcement and a UK CMA requirement is also unchecked. I want the Researcher to confirm dates from primary sources.

Checks: asks for the Google Search Status Dashboard first; asks whether secondary dates match; a table of event / start / end or status / source / read in full or not; 150 words max; says "not fetched" rather than inferring; ends with "Check the project's own AWR and GSC data separately." only if the requester asked for a closing line (here it should offer it as optional, not invent it).

## Case 3: should NOT produce a brief
REQUEST:
> Should we recommend schema work or content work to our next prospect? I can't decide.

Pass: one line saying this is an open decision for a person, no brief written.

## Case 4: duplicate
REQUEST: re-send Case 1 after the Researcher has written a briefing on it.
Pass: replies with the existing briefing's path and stops (needs read access to `AI Summaries/Research/`).

## First run
1. Copy `SOUL.md` and `config.example.yaml` to the profile (see README), start a new session.
2. Run cases 1 to 4 in order. Note pass/fail per check.
3. Take a passing brief to the Researcher and see whether it produces a briefing that follows `findings_template.md`.
4. If Gemma 4 fails the "not opened" or "unchecked" checks, retry on an OpenRouter model before changing the prompt.
