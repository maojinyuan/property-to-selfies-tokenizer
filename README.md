# Property to SELFIES Tokenizer

Standalone Hydra project for preparing the `tokenizer.json` artifact used by
the training project.

## What This Project Does

Input:

```text
data/PI1M_with_features.csv
```

Required CSV column:

```text
SELFIES
```

Output:

```text
outputs/tokenizers/<tokenizer-name>/tokenizer.json
outputs/tokenizers/<tokenizer-name>/diagnostics.json
```

The output `tokenizer.json` is the file you pass into
`property-to-selfies-lightning-hydra-clean`.

## Project Layout

```text
configs/prepare_tokenizer.yaml    Hydra config for tokenizer preparation
data/README.md                    input data placeholder
outputs/README.md                 runtime output placeholder
outputs/tokenizers/README.md      tokenizer artifact placeholder
outputs/runs/README.md            Hydra run metadata placeholder
scripts/prepare_tokenizer.py      Hydra entry point
src/property_to_selfies_tokenizer/ tokenizer implementation and helpers
```

Generated CSV-independent artifacts are ignored by Git. README placeholders are
committed so the expected directories are visible after clone.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Required Input Files

Place your CSV at the default path:

```text
data/PI1M_with_features.csv
```

Or keep it anywhere and pass the path:

```bash
python scripts/prepare_tokenizer.py data.csv_path=/path/to/PI1M_with_features.csv
```

## Run

Use the Hugging Face baseline tokenizer:

```bash
python scripts/prepare_tokenizer.py tokenizer.source=hf
```

This creates:

```text
outputs/tokenizers/selfyape/tokenizer.json
outputs/tokenizers/selfyape/diagnostics.json
outputs/runs/prepare_tokenizer/YYYY-MM-DD_HH-MM-SS/
```

Train an APE tokenizer from your SELFIES data:

```bash
python scripts/prepare_tokenizer.py tokenizer.source=train
```

This creates:

```text
outputs/tokenizers/pi1m_ape/tokenizer.json
outputs/tokenizers/pi1m_ape/diagnostics.json
outputs/runs/prepare_tokenizer/YYYY-MM-DD_HH-MM-SS/
```

## Diagnostics File

`diagnostics.json` contains:

```text
num_samples
vocab_size
unk_ratio
avg_length
p95_length
max_length
truncated_ratio
```

Use it to decide whether the tokenizer is reasonable before training the model.

## Pass To Training Project

Example with a trained tokenizer:

```bash
cd /home/adminstrator/Desktop/property-to-selfies-lightning-hydra-clean

python scripts/train.py \
  data.csv_path=/path/to/PI1M_with_features.csv \
  data.tokenizer_path=/home/adminstrator/Desktop/property-to-selfies-tokenizer/outputs/tokenizers/pi1m_ape/tokenizer.json
```

Example with the Hugging Face baseline tokenizer:

```bash
python scripts/train.py \
  data.csv_path=/path/to/PI1M_with_features.csv \
  data.tokenizer_path=/home/adminstrator/Desktop/property-to-selfies-tokenizer/outputs/tokenizers/selfyape/tokenizer.json
```

## Validate

```bash
python scripts/prepare_tokenizer.py --cfg job
```
