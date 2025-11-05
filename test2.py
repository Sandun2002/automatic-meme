while True:
    a = float(input("Enter the First Number: "))
    b = float(input("Enter the Second Number: "))

    if a > b:
        print ("First Number is bigger than second")

    elif a < b:
        print ("Second number is bigger than First")

    else: 
        print ("Both numbers have the same value")

    exit_pro = input("Do you want to continue (Y/N)")
    if exit_pro == "n":
         exit()
