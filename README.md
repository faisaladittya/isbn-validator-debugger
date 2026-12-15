# ISBN Validator Debugger

A Python script (`isbn_validator.py`) that validates ISBN-10 and ISBN-13 codes by fixing syntax/runtime errors, validating comma-separated inputs, and verifying check digits.

## Key Fixes & Features
- **Input & Format Validation:** Handles missing commas, non-numeric lengths, invalid lengths (`10` or `13` only), and length mismatches.
- **Exception Handling:** Safely handles `ValueError` and invalid characters without crashing.
- **ISBN-10 & ISBN-13 Verification:** Validates main digits and checks the expected check digit (including `'X'` for ISBN-10 when applicable).

## Usage
```bash
python isbn_validator.py
```
