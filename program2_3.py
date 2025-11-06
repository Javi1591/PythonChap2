#### Xavier Nazario
#### Student ID 2512208
## Precode
## Step 1 Get price and number of said item and
##  assign variables item_price and amount.
## Step 2 Convert sales tax rate of 7% to decimal
##  and assign proper constant SALES_TAX.
## Step 3 Calculate price before tax by multiplying
##  item price and amount then assign variable
##  subtotal.
## Step 4 Display subtotal with commas and currency.
## Step 5 Calculate sales tax by multipling subtotal
##  price and sales tax then assign sales_tax
##  variable.
## Step 6 Display sales tax with commas and currency.
## Step 7 Calculate total by adding sales tax
##  and subtotal the assign total_due variable.
## Step 8 Display total purchase with commas and currency.

#Code for program2_3.py

def main():

# Get price and amount of item and assign variables
    item_price = float(input("Enter the item's unit price "))
    amount = int(input('Enter the quantity '))

# Convert sales tax and assign proper constant
    SALES_TAX = 7 / 100

# Calculate subtotal and assign variable then display
    subtotal = item_price * amount
    print(f'The subtotal is ${subtotal:,.2f}')

# Calculate sales tax and assign variable then display
    sales_tax = SALES_TAX * subtotal
    print(f'Sales tax is ${sales_tax:,.2f}')

# Calculate total due and assign variable and display
    total_due = sales_tax + subtotal
    print(f'Total due is ${total_due:,.2f}')

main()
