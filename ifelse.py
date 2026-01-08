# num = input("Enter a number: ")

# if num.isdigit():
#     num = int(num)

#     if num > 0:
#         print("Positive")
#     else:
#         if num == 0:
#             print("Zero")
#         else:
#             print("Negative")
# else:
#     print("Invalid input")

#check a value is lowercase or uppercase or digit
# ch = input("Enter a character: ")

# if ch.islower():
#     print("Lowercase letter")
# elif ch.isupper():
#     print("Uppercase letter")
# elif ch.isdigit():
#     print("Digit")
# else:
#     print("Special character")

ch = input("Enter a character: ")

if ch>='a' or ch<='z':
    print("Lowercase letter")
elif ch>='A' or ch<='Z':
    print("Uppercase letter")
elif ch>=0 or ch<=10:
    print("Digit")
else:
    print("Special character")



    






