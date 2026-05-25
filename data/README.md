# Data Directory

Place local CSV data here. The default config expects:

```text
data/PI1M_with_features.csv
```

CSV files are ignored by Git. You can also override the path:

```bash
python scripts/prepare_tokenizer.py data.csv_path=/absolute/path/to/PI1M_with_features.csv
```
