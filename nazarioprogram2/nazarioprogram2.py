#### Xavier Nazario
#### COP 1000
## Pseudocode
## Step 1 Import temps module
##  MAIN FUNCTION
## Step 1 Get temperature as integer.
## Step 2 Get temperature scale entered, Celsius/Fahrenheit.
## Step 3 Call cel to fah or fah to cel function, based on
##  user input.
## Step 4 Display temperature conversion and format accordingly.
##  CELSIUS TO FAHRENHEIT CONV FUNC
## Step 1 Calculate c/f formula
## Step 2 Format displayed output to tenths place.
##  FAHRENHEIT TO CELSIUS CONV FUNC
## Step 1 Calculate the temp in C to F.
## Step 2 Format displayed output to tenths place.

## Code

# Import temps module
import temps as t

# Define main function
def main():

# Set celcius and fahrenheit variables
    c = 0
    f = 32

# Get temperature and scale used
    temp = int(input('Enter a temperature'))
    scale = input('Was that input Fahrenheit or Celsius c/f?')

# If scale is c, use c_to_f, else scale is f and use f_to_c
    if scale != c:
        ctemp = t.f_to_c(temp)
        print(f'{temp} Fahrenheit equals {ctemp:,.3f} Celsius')
    else:
        t.c_to_f(temp,c)

main()
