print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

print("You're at a cross road. Where do you want to go?")
type = str(input("Type 'left' or 'right'\n"))

if type == "left":
    print("You've come to a lake. There is an island in the middle of the lake.")
    type1 = str(input("Type 'wait' to wait for a boat. Type 'swim' to swim across. \n"))
    if type1 == "wait":
        print("You arrive at the island unharmed. There is a house with 3 doors.")

        type2 = str(input("One red, one yellow and one blue. Which colour do you choose?\n"))
        if type2 == "yellow":
            print("You found the treasure! You Win!")
        elif type2 == "blue":
            print("You enter a room of beasts. Game Over.")
        elif type2 == "red":
            print("It's a room full of fire. Game Over.")
    elif type1 == "swim":
        print("You get attacked by an angry trout. Game Over.")

elif type == "right":
    print("You fell into a hole. Game Over.")
else:
    print("enter a valid button")




