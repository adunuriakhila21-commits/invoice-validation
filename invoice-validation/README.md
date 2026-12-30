# Invoice Total Calculator

## Project Description
A Python-based invoice processing program that reads invoice details from a CSV file, calculates invoice totals, validates quantities, and records invalid data in an error log.

## Features
- Reads invoice data using Python CSV module.
- Calculates subtotal, tax, and final invoice total.
- Uses Decimal for accurate decimal calculations.
- Validates invoice quantities.
- Handles invalid quantity formats using try-except.
- Saves valid invoice records to output.csv.
- Records invalid entries in error_log.txt.
- Handles empty CSV input.

## Technologies Used
- Python
- CSV Module
- Decimal Module
- Exception Handling

## Project Files
- `invoice-validation/main.py` – Main Python program.
- `invoice-validation/practice-data (1).csv` – Input invoice data.
- `invoice-validation/output.csv` – Processed invoice details.
- `invoice-validation/error_log.txt` – Invalid invoice records.

## How to Run

1. Install Python.
2. Open the terminal in the repository folder.
3. Navigate to the project folder:

```bash
cd invoice-validation
python main.py

## Testing
The following test cases were performed:

| Test Case | Expected Result |
|---|---|
| Valid quantity | Invoice processed |
| Empty CSV | Header-only output |
| Zero quantity | Invalid quantity logged |
| Negative quantity | Invalid quantity logged |
| Non-numeric quantity | ValueError handled |
| Valid input | Error log remains empty |

## Output
Valid invoice records are stored in `output.csv`, and invalid records are stored in `error_log.txt`.

## Assumptions
- Invoice quantities must be positive integers.
- Unit price and tax rate are processed using Decimal.
- Tax rate is provided as a percentage.
- Input CSV contains the required column names.

## Limitations
- The program validates quantity values only.
- Invalid quantity records are skipped and logged.
- Invalid unit price or tax rate formats are not separately handled.
- Input date format is not validated.

## Author
Akshitha Dommati