## Custom Module for Temperature
##  Scale conversion formula
# c_to_f formula is F=temp*1.8+32.00 to 3 decimals, void function
# f_to_c formula is C=(temp-32)/1.8, value-returning function

#### temps.py

def c_to_f(temp,c):     ## void function
    ftemp = temp * 1.8 + 32.00
    print(f'{temp} Celsius is {ftemp:,.3f} Fahrenheit')

def f_to_c(temp):       ## value returning function
    return (temp - 32) / 1.8
