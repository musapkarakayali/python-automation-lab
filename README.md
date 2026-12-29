# Python Automation Lab

Small command-line utilities with reproducible examples. Python 3.10+ and the standard library are enough.

## 01 · Batch JSON checker

Validate a folder of configuration files before shipping a release. The checker reads one file at a time, reports syntax errors with line and column numbers, and leaves files unchanged.

~~~sh
python3 json_check.py examples
# OK   examples/sample.json
# 1 checked, 0 failed
~~~

Pass multiple paths to combine individual files and recursive directory scans. Directories match *.json files. Explicit paths may have any extension.

| Exit | Meaning |
| --- | --- |
| 0 | All discovered files passed |
| 1 | At least one failed to open or parse |
| 2 | No files found or invalid arguments |

Input must be UTF-8. NaN and infinity are rejected. This is a syntax check, so duplicate keys are accepted. Each document must fit in memory. Use readable directories as inaccessible subdirectories can be skipped by pathlib.

## Tests

Run the suite with `python3 -m unittest -v` from the repository root.
