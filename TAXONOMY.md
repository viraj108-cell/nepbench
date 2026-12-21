# Phenomena

Each phenomenon has a short id used in file names and item ids. Items go in `data/<phenomenon>.jsonl` with ids like `<prefix>-0001`.

| phenomenon | prefix | What the pair tests |
|---|---|---|
| ergative | erg | *-le* on subjects of transitive verbs in perfective/past contexts, and its absence on intransitive subjects |
| case | case | dative/accusative *-lāī*, locative *-mā*, ablative *-bāṭa/-dekhi*, instrumental *-le* |
| agreement | agr | verb agreement with subject person, number and gender |
| genitive | gen | *-ko / -kā / -kī* agreeing with the possessed noun |
| copula | cop | हो-forms (identity, class) vs छ-forms (location, existence, state) |
| negation | neg | negative verb forms (*na-*, *-na*, छैन, होइन) and their placement |
| tense_aspect | ta | past, perfect, habitual, progressive, future forms and their compatibility with time adverbs |
| classifier | clf | numeral classifiers वटा and जना, and their use with counted nouns |
| plural | pl | *-harū* and plural agreement |
| postposition | pp | postposition choice and form (*-sãga*, *-ko lāgi*, *-tira*, *-māthi*) |
| causative | caus | causative verb formation (*-āu-*) and its argument structure |
| compound_verb | cv | light verbs and vector verbs (*di-*, *li-*, *sak-*, *ā-*, *jā-*) |
| participle | part | participles and relative-clause forms (*-eko*, *-ne*) |
| conditional | cond | conditional forms (*-e bhane*, *-yo bhane*) and their consequent clauses |
| evidential | evid | mirative/evidential रहेछ and its compatibility with first-person, new-information contexts |
| word_order | wo | SOV order and the limits of scrambling |
| reduplication | redup | echo and reduplicated forms where only one form is natural |

## Excluded for now

**Honorifics and honorific agreement** are out of scope until a related paper finishes review. Don't add pairs whose contrast is honorific level (तँ/तिमी/तपाईं/हजुर forms and their verb agreement).

## Adding a phenomenon

Add a row here in the same PR as its first items. Keep prefixes 2 to 5 lowercase letters.
