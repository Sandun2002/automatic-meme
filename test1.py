while True:
    a = int(input("Enter the Number: "))
    if a % 2 == 0:
        print ("Entered number is Even")
    else:
        print ("Entered number is Odd")
    exit_programme = input("Do you want to continue (Y/N)")
    if exit_programme == "n":
        exit()