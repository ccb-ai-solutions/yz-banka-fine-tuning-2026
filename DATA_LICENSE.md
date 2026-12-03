# Data licence

The dataset of this study and the results it publishes are licensed under the
**Creative Commons Attribution 4.0 International licence (CC BY 4.0)**:
https://creativecommons.org/licenses/by/4.0/

This covers:

- `data/`: the questions, target answers, key facts, passages and the fictional company documents;
- `results/`: the per-question checks, the model answers and the judge's verdicts;
- `recipe/` and `hf/`: the training settings and the sources of the Hugging Face cards.

Please attribute as in [CITATION.cff](CITATION.cff) (BibTeX in the README).

**Exceptions.** These keep their own terms (details in [NOTICE](NOTICE)):

| Material | Terms |
|---|---|
| `data/documents/official/*.md` and the passages taken from them (official Turkish law texts) | not copyrighted (FSEK md. 31) |
| The system prompt in `messages[0]` of every example (from YZ Saha Testi 2026) | Apache-2.0 |
| Model outputs in `results/` (answers, the judge's verdicts) | produced by the models named in each record, under their providers' terms |

The code is licensed separately under Apache-2.0 ([LICENSE](LICENSE)). The model weights published on Hugging Face
are licensed under Apache-2.0.
