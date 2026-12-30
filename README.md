# Spreadsheet Record Validator

A small Python project that checks the records in a CSV file and reports how many have problems. It looks for missing values, duplicate IDs, and invalid dates, then counts the total, problematic, and valid records.

## What problem does it solve?

Large data files often contain malformed records caused by human error or earlier updates. Finding them by hand is slow, and it's easy to miss some. This project automates that check for CSV files.

## How does it work?

The program loads the CSV file you choose, or `data/records.csv` if you don't name one, and confirms that it has the required columns: `id`, `name`, `email`, and `date`. It then checks every record and prints a summary:

    {'total_records': 6, 'missing_records': 2, 'duplicate_records': 2, 'invalid_dates': 1, 'problematic_records': 5, 'valid_records': 1}

A record with several problems is counted only once in `problematic_records`.

## Who is it for?

Anyone who works with a lot of data but lacks the time or tools to check it all by hand, such as data analysts, accountants, financial analysts, researchers, and supply chain or operations professionals.

## Features

- Checks any CSV file you name on the command line
- Confirms that all required columns are present, and names any that are missing
- Finds records with missing values
- Finds records that share the same `id`
- Finds dates that can't be read
- Reports the total, problematic, and valid record counts

## Installation

You need Python installed. This project was developed with Python 3.12.

1. Download or clone this repository, then open a terminal in the project folder.
2. Create a virtual environment:

   ```powershell
   python -m venv .venv
   ```

3. Install the dependencies:

   ```powershell
   .venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

These commands are for Windows. On macOS or Linux, use `python3` to create the environment, and `.venv/bin/python` in place of `.venv\Scripts\python.exe`.

## Usage

1. Prepare a CSV file. The first row must contain the column names:

   ```csv
   id,name,email,date
   1,John Smith,john@example.com,2026-12-20
   2,Sarah Lee,sarah@example.com,2026-12-21
   ```

2. Run the program from the project folder, followed by the path to your file:

   ```powershell
   .venv\Scripts\python.exe main.py "C:\path\to\your_file.csv"
   ```

   Keep the quotes if the path contains spaces. If you leave the path out, the program checks the sample file, `data/records.csv`:

   ```powershell
   .venv\Scripts\python.exe main.py
   ```

The summary is printed in the terminal. If the file or a required column is missing, an error message is printed instead. To see the available options, run `main.py` with `--help`.

## Testing

Run the tests from the project folder:

```powershell
.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The tests cover valid records, missing values, duplicate IDs, invalid dates, records with several problems, and missing columns.

## Known Limitations

- **Emails aren't validated.** The program checks that the `email` column exists and that each record has a value, but any text is accepted.
- **Mixed date formats can be flagged by mistake.** The expected format is normally taken from the first date in the file, so valid dates written in another style may be counted as invalid. Use one format throughout, such as `2026-12-20`.
- **Only empty values count as missing.** Cells that contain only spaces are accepted, as are very short values such as a single letter.
- **Duplicates are found by `id` only.** The same person entered twice under different IDs isn't detected.
- **The required columns are fixed.** You can choose which file to check, but checking a different set of columns means editing the code.
- **The report contains counts only.** It doesn't show which records have problems, and the program doesn't fix them. You need to find and correct them in the file yourself.

## Future Development

This project is in its early stages. The current version is v0.1.0, and later plans may change.

| Version | Planned work |
|---|---|
| v0.1.0 (current) | CSV validation and summary reporting |
| v0.2.0 | Configurable file path and validation rules |
| v0.3.0 | Detailed reports, Excel and JSON support |
| v0.4.0 | Automated record cleaning |
| v0.5.0 | To be decided |
| v0.6.0 | Charts and graphs in Excel |
| v0.7.0 | Calculations or AI integration (to be decided) |
| v0.8.0 | Email integration or live data (to be decided) |

## License

This project is available under the [MIT License](LICENSE).
