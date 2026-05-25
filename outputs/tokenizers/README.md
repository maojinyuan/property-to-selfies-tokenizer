# Tokenizer Artifacts

Generated tokenizer artifacts are written here.

Hugging Face baseline tokenizer:

```text
outputs/tokenizers/selfyape/tokenizer.json
outputs/tokenizers/selfyape/diagnostics.json
```

APE tokenizer trained from your CSV:

```text
outputs/tokenizers/pi1m_ape/tokenizer.json
outputs/tokenizers/pi1m_ape/diagnostics.json
```

Pass the `tokenizer.json` path to the training project via:

```bash
python scripts/train.py data.tokenizer_path=/path/to/tokenizer.json
```
