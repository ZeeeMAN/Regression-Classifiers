# unit = input("Is this temperature in Celsius or fahrenheit (C/F): ")
# temp = float(input("Enter the Temperature"))
#
# if unit == "C"
#     temp = (9*temp)
# elif unit == "F":
#     pass
# else:
#     print(f"{unit} ")
# temp = 25
# is_raining = False
#
# if temp > 35 or temp < 0 or is_raining:
#     print("the outdoor event is called")
# else:
#     print("")

# num = 5
# print( "positive" if num % 2 ==0 else "negative")

#
# import random
#
# number = random.randint(1, 100)
# attempts = 0
#
# print("I'm thinking of a number between 1 and 100.")
#
# while True:
#     guess = input("Your guess: ")
#
#     if not guess.isdigit():
#         print("Please enter a valid number.")
#         continue
#
#     guess = int(guess)
#     attempts += 1
#
#     if guess < number:
#         print("Too low! Try again.")
#     elif guess > number:
#         print("Too high! Try again.")
#     else:
#         print(f"Congratulations! You guessed it in {attempts} tries.")
#         break
#
# for i in range(5):
#     if i == 3:
#         break
#     print(i)
#

for i in range(5):
    if i == 3:
        continue
    print(i)