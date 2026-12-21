# Daily run instructions

This repo grows by one reviewed batch per weekday. A scheduled task runs this procedure. The maintainer (Biraj, a native Nepali speaker) reviews each PR on his phone and merges it. Merging is the native-speaker check, so the PR must be easy to review on a small screen.

## Procedure

1. **Stop date.** If today is after 2027-12-21, do nothing except report that the one-year run has ended and the scheduled task can be deleted.
2. **Backlog check.** `gh pr list --repo viraj108-cell/nepbench --label daily --state open`. If 3 or more daily PRs are open, make no new batch. Report "Skipped: N daily PRs waiting for review" and stop.
3. **Read state.** Read `TAXONOMY.md`, `RUNLOG.md`, every file in `data/`, and the diff of every open daily PR (`gh pr diff <n>`). New items must not duplicate anything in `main` or in an open PR, including near-duplicates that reuse the same sentence frame.
4. **Pick focus.** Pick 2 phenomena, preferring those with the fewest items (count `main` plus open PRs), and rotate so the same pair isn't picked twice in a row. Check `RUNLOG.md` for recent picks. Every few weeks, if a phenomenon worth testing is missing from `TAXONOMY.md`, add it as a new row and give it this run's batch.
5. **Write the batch.** About 20 new pairs, split across the two phenomena. Rules:
   - Follow `CONTRIBUTING.md` exactly: one difference per pair, natural everyday sentences, original wording.
   - The `bad` sentence must be ungrammatical for any native speaker, including in casual speech. Nepali drops *-le* and other markers colloquially more than textbooks admit. If a "bad" form is something people actually say, don't use it.
   - Vary subjects, verbs, tense, sentence length and vocabulary. Mix difficulty levels, with at least a quarter at difficulty 2 or 3.
   - No honorific contrasts, and avoid second-person pronouns entirely; the validator rejects them.
   - Quality beats count. Ship 12 solid pairs rather than 20 with doubtful ones.
   - Continue id numbering from the highest id in `main` plus open PRs for that prefix, so ids never collide when PRs merge in any order.
6. **Check.** `python3 scripts/validate.py` must pass. Then `python3 scripts/stats.py --write`.
7. **Log.** Append one line to `RUNLOG.md`: `- YYYY-MM-DD: <phenomena> (+N items)`.
8. **Open the PR.**
   - Branch `daily/YYYY-MM-DD` from latest `origin/main`.
   - Commit message: `Add N <phenomenon> / <phenomenon> pairs (YYYY-MM-DD)`.
   - Push with `git -c push.negotiate=true push -u origin <branch>`.
   - `gh pr create --label daily` with title `Daily batch YYYY-MM-DD: <phenomena>`. Create the `daily` label first if it doesn't exist.
   - PR body: first a short "Least sure about" list naming the ids most likely to need a fix, and why. Then one line per item: `` `id` good ✓ / bad ✗ (contrast) ``. Keep it readable on a phone. No romanization in the body.
9. **Report.** One or two sentences: the PR link, how many items, which phenomena, and the ids flagged as least sure.

## Don'ts

- Never push to `main` directly. Never merge PRs.
- Never edit items that are already in `main` unless the maintainer asks in a PR comment. Read comments on recently merged and closed daily PRs and apply any standing feedback to this batch.
- Never copy sentences from textbooks, websites or other datasets.
