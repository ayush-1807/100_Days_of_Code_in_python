# print("Welcome to the rollercoaster!")
# height = int(input("What is your height in cm? "))
#
# if height >= 120:
#     print("You can ride the rollercoaster")
#     age =  int(input("what is your age?"))
#     if age <= 12:
#         print("pay 5$")
#     elif age<= 18:
#         print("pay 10$")
#     else:
#         print("please pay 12$")
# else:
#     print("Sorry you have to grow taller before you can ride.")

maths_score = int(input("enter your maths score"))
english_score = int(input("enter your english score"))

if maths_score >= 90:
    if english_score >= 90:
        print("you are good at everything")
    else:
        print("you are good at maths")
    if english_score >= 90:
        print("you are good at english")