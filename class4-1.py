oranges = 100
selling = 120 
if oranges < selling:
    profit = selling - oranges
    print("you made a profit of" , profit, "rupees")
else: 
    loss = oranges - selling
    print("You lost" , loss, "rupees")




number = int(input("Give me a number to see if its odd or even"))
if number%2 == 0:
    print(" Your number is even")
else:
    print("Your number is odd")