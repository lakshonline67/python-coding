medical = input("Do you have a mecidal cause? Answer in Y or N")

if medical == "Y":
    print("You can give the exam!")

elif medical == "N":
    att = int(input("What is your attendence?"))
    if att >= 75:
        print("You can give the exam")
       
    else:
        print("You cannot give the exam")
    