money = int(input("how much money to get in notes?"))
notes100 = money//100
notes50 = money%100//50
notes10 = money%100%50//10
print( notes100, ",100 rupee notes", notes50, ",50 rupee notes", notes10, ",10 rupee notes")