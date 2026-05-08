# validate user input exercise
#  1. username is no more than 12 characters
#  2. username must not contain spaces
# 3. username must not contain digits


username = input("enter username: ")

if len(username) > 12:
    print("your username can't be longer than 12 characters")
elif not username.find(" ") == -1:
    print("your username cant't contain spaces")
elif not username.isalpha():
    print("your username isn't alphanumeric")
else:
    print( f"welcome {username}")