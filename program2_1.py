#### Xavier Nazario
#### Student ID 2512208
## Pseudocode
## Step 1 Get miles including decimal point from user
##  and assign total_miles variable.
## Step 2 Set kilometer proper constant of 1.609344
## Step 3 Calculate total kilometers by multiplying by kilometer
##  distance and assign total_kilometers variable.
## Step 4 Display the results including both distances and 3
##  decimal places.


# Code for Program 2.1.py

def main():
# Get miles from user and assign total_miles
# variable
    total_miles = (float(input('Enter the miles: ')))

# Mile to kilometer conversion and proper constant
# assignment
    KILOMETER = 1.609344

# Calculate user total miles to total kilometers and
# assign variable
    total_kilometers = total_miles * KILOMETER

#Display the results
    print(f'{total_miles}',
          'miles is',
          f'{total_kilometers:.3f}',
          'kilometers')
main()
