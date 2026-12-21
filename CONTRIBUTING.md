# Contributing

## What makes a good item

1. **One difference.** `good` and `bad` differ in one place: one suffix, one word, or one word swap. If you need to change two things to make the bad sentence bad, it's two items or none.
2. **The bad one is actually bad.** Use a contrast every native speaker would reject. If the bad version is fine in casual speech or a regional dialect, the pair is not valid. Leave it out, or say so in `notes` and set `"disputed": true`.
3. **Natural sentences.** Use everyday vocabulary and short sentences. Avoid anything you would only see in textbook drills.
4. **No honorific contrasts** (see `TAXONOMY.md`).
5. **Original sentences.** Don't copy from textbooks, news, or other datasets.

## Fields

| field | required | notes |
|---|---|---|
| `id` | yes | `<prefix>-NNNN`, unique, sequential within its file |
| `phenomenon` | yes | must match a row in `TAXONOMY.md` |
| `good` | yes | Devanagari, ends with `।` or `?` |
| `bad` | yes | Devanagari, same punctuation as `good` |
| `good_rom`, `bad_rom` | yes | IAST-style romanization |
| `translation` | yes | English translation of `good` |
| `contrast` | yes | one line saying what makes `bad` ungrammatical |
| `difficulty` | yes | 1, 2 or 3 |
| `added` | yes | `YYYY-MM-DD` |
| `notes` | no | anything a reviewer should know |
| `disputed` | no | `true` if native speakers disagree |

## Before opening a PR

```bash
python scripts/validate.py
python scripts/stats.py --write
```

## Review

Merging a PR means a native speaker has read every pair in it. Reviewers can edit items in the PR, delete them, or set `disputed`. Anything they aren't sure about gets deleted rather than merged.
