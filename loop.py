# ___gdp_growth = [1.2, 1.5, 2.1, 1.8]
from more_itertools.recipes import is_prime

# for i in gdp_growth:
#     print("quareterly" , i)___
#
# array = ["zee", "ankit", "rishi"]
# print(array)



num = int(input("Enter a number: "))

if num <= 2:
        print("Sorry, the number cannot be less than 2.")
else:
    is_prime=True
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            is_prime=False
            break
    if is_prime:
         print (f"{num} is prime")
    else:
         print (f"{num} is not prime")
