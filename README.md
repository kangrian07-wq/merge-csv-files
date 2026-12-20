# merge-csv-files

Merge many CSV files into one — monthly exports, per-branch reports,
per-class sheets — even when one file has an extra column. Zero dependencies.

Columns are the **union** of all inputs in first-seen order; rows from a file
that lacks a column get a blank there. Nothing is silently dropped.

## Try it in 1 minute

```bash
git clone https://github.com/kangrian07-wq/merge-csv-files
cd merge-csv-files
python3 merge_csv_files.py examples/jan.csv examples/feb.csv --add-source
```

```csv
name,score,note,source_file
Ana,90,,jan.csv
Budi,75,,jan.csv
Ana,95,improved,feb.csv
Citra,88,,feb.csv
```

## Options

- `-o merged.csv` — write to a file instead of stdout
- `--add-source` — add a `source_file` column so every row keeps its origin

Handles UTF-8 BOM (common in Excel exports) automatically.

## Tests

```bash
python3 -m unittest -v
```

## License

MIT
