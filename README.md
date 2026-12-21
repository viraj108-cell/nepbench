# nepbench

An open benchmark of Nepali grammar for language models. It grows every weekday.

Each item is a **minimal pair**: two Nepali sentences that differ in one place, where one is grammatical and the other is not. A model passes the item if it gives the grammatical sentence a higher probability. This is the same setup as BLiMP for English, applied to a language that has very little evaluation data of its own.

Every item in `main` has been checked by a native Nepali speaker before merge. Candidate items arrive as daily pull requests and are only merged after review.

## What's covered

Phenomena are listed in [`TAXONOMY.md`](TAXONOMY.md). They include ergative *-le*, case postpositions, subject-verb agreement, genitive agreement, the copulas हो and छ, classifiers, negation, tense and aspect, causatives, compound verbs, participles, conditionals, and evidential रहेछ.

<!-- STATS:START -->
| Phenomenon | Items |
|---|---|
| **Total** | **0** |
<!-- STATS:END -->

## Data format

One JSON object per line in `data/<phenomenon>.jsonl`:

```json
{
  "id": "cop-0001",
  "phenomenon": "copula",
  "good": "म विद्यार्थी हुँ।",
  "bad": "म विद्यार्थी छु।",
  "good_rom": "ma vidyārthī hũ.",
  "bad_rom": "ma vidyārthī chu.",
  "translation": "I am a student.",
  "contrast": "identity/class membership takes हो-forms, not छ-forms",
  "difficulty": 1,
  "added": "2026-12-22"
}
```

`difficulty` runs from 1 (a learner would get it) to 3 (needs real fluency). Full field rules are in [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Running a model on it

```bash
pip install torch transformers
python eval/minimal_pairs.py --model <huggingface-model-id>
```

This prints accuracy overall and per phenomenon.

## Contributing

Native speakers are very welcome. See [`CONTRIBUTING.md`](CONTRIBUTING.md). The most useful contribution is checking open pull requests and flagging items that sound wrong.

## License

Data: CC BY 4.0. Code: MIT. See [`LICENSE`](LICENSE).

Maintained by Biraj Ghimire ([@viraj108-cell](https://github.com/viraj108-cell)).
