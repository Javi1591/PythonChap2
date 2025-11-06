#### Xavier Nazario
#### Student ID 2512208
## Pseudocode
## Step 1 Get numerator of improper fraction and
##  assign variable x.
## Step 2 Get denominator of improper fraction and
##  assign variable y.
## Step 3 Convert the improper fraction to a mixed
##  a whole number and its quotient by using integer
##  and remainder division and assign variables a and b.
## Step 4 Display the mixed number.

# Code for Program2_2.py

def main():
# Get numerator
    x = (int(input('Enter the numerator ')))

# Get denominator
    y = (int(input('Enter the denominator ')))

# Conversion of fraction
    a = x // y
    b = x % y
    
# Display results
    print('As a mixed number that is',
          f'{a}',
          'and',
          f'{b}/{y}')
main()
