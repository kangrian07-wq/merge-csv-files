#!/usr/bin/env python3
"""Merge many CSV files into one.

Monthly exports, per-branch reports, per-class grade sheets: same shape,
different files, sometimes an extra column in one of them. This merges
them into a single CSV using the union of all columns (in first-seen
order), filling blanks where a file lacks a column. Optionally adds a
column recording which file each row came from. Standard library only.
"""
import argparse, csv, os, sys

def merge(paths, add_source=False, source_column="source_file", encoding="utf-8-sig"):
    columns, rows = [], []
    for path in paths:
        with open(path, newline="", encoding=encoding) as f:
            reader = csv.DictReader(f)
            if reader.fieldnames is None:
                continue
            for col in reader.fieldnames:
                if col not in columns:
                    columns.append(col)
            for row in reader:
                clean = {k: (v if v is not None else "") for k, v in row.items() if k}
                if add_source:
                    clean[source_column] = os.path.basename(path)
                rows.append(clean)
    if add_source and source_column not in columns:
        columns.append(source_column)
    return columns, rows

def write_csv(columns, rows, out):
    writer = csv.DictWriter(out, fieldnames=columns, extrasaction="ignore")
    writer.writeheader()
    for row in rows:
        writer.writerow({c: row.get(c, "") for c in columns})

def main(argv=None):
    p = argparse.ArgumentParser(description="Merge CSV files into one (union of columns).")
    p.add_argument("inputs", nargs="+", help="CSV files to merge, in order")
    p.add_argument("-o", "--output", help="output file (default: stdout)")
    p.add_argument("--add-source", action="store_true",
                   help="add a source_file column with each row's origin file")
    a = p.parse_args(argv)
    columns, rows = merge(a.inputs, add_source=a.add_source)
    if a.output:
        with open(a.output, "w", newline="", encoding="utf-8") as f:
            write_csv(columns, rows, f)
        print(f"Merged {len(a.inputs)} file(s), {len(rows)} row(s) -> {a.output}",
              file=sys.stderr)
    else:
        write_csv(columns, rows, sys.stdout)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
