# Program 2 – Python Fundamentals

A collection of three introductory Python programs demonstrating input handling, arithmetic operations, numeric formatting, and user-defined constants.  
Each script builds on core programming concepts and problem-solving through pseudocode and step-by-step execution.

---

## Program 1 – Miles to Kilometers Converter (`program2_1.py`)

### Description
A simple conversion program that converts a user-entered distance in miles to kilometers.  
Demonstrates numeric input, use of constants, floating-point arithmetic, and formatted output.

### Features
- Accepts a decimal input for total miles.
- Converts miles to kilometers using the constant `1.609344`.
- Displays both values with three decimal places.

### Files
- `program2_1.py` — complete implementation:contentReference[oaicite:0]{index=0}.

### Notes
- Demonstrates floating-point operations and formatting using f-strings.  
- Reinforces the concept of constants and simple arithmetic conversion.  
- References:
  - *Python 3 Documentation – Numeric Types and Formatting*  
  - *Python for Beginners – Arithmetic and Input Handling*

---

## Program 2 – Improper Fraction to Mixed Number (`program2_2.py`)

### Description
A program that converts an improper fraction into a mixed number by separating the whole number and fractional parts.  
Demonstrates integer division, modulus operations, and formatted text output.

### Features
- Accepts integer input for numerator and denominator.
- Uses integer division (`//`) to calculate the whole number.
- Uses the remainder operator (`%`) to calculate the fractional part.
- Displays the result as a properly formatted mixed number.

### Files
- `program2_2.py` — complete implementation:contentReference[oaicite:1]{index=1}.

### Notes
- Demonstrates the use of integer arithmetic and modular division.
- Reinforces division logic and formatted string output.
- References:
  - *Python 3 Documentation – Arithmetic Operators*  
  - *Python for Beginners – Division and Modulus Operations*

---

## Program 3 – Sales Tax Calculator (`program2_3.py`)

### Description
A Python program that calculates the subtotal, sales tax, and total due for a purchase.  
Demonstrates numeric input, constants, formatted monetary output, and basic financial arithmetic.

### Features
- Accepts the unit price and quantity of an item.
- Defines a constant `SALES_TAX` as 7%.
- Calculates and displays:
  - Subtotal  
  - Sales tax amount  
  - Total amount due
- Formats output with commas and two decimal places for currency display.

### Files
- `program2_3.py` — complete implementation:contentReference[oaicite:2]{index=2}.

### Notes
- Demonstrates variable usage, arithmetic expressions, and formatting with `f'{value:,.2f}'`.
- Reinforces calculation sequencing and user-friendly output presentation.
- References:
  - *Python 3 Documentation – Input and Output*  
  - *Python 3 f-string Formatting Guide*  
  - *Real Python – Handling Numeric Precision and Currency Display*

---

## How to Run

### Requirements
- Python 3.8 or newer

### Execution
Run each program separately from the command line:
```bash
python program2_1.py
python program2_2.py
python program2_3.py
