while True:

    num1 = float(input("Enter the first Number: "))
    operator = (input("Enter the operator: "))
    num2 = float(input("Enter the second Number: "))
    

    if operator == "+":
        print (f"Answer is: {num1 + num2}")

    elif operator == "-":
        print (f"Answer is: {num1 - num2}")

    elif operator == "*":
        print (f"Answer is: {num1 * num2}")

    elif operator == "/":
    
        if num2 == 0:
            print ("Can't divide by Zero")
        else:
            print (f"Answer is: {num1 / num2}")
    else: 
        print("Invalid Operator")
        
    
    end_programme = input("Do you want Continue (Y/N)")
    if end_programme == "n":
        exit()