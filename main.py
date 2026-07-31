import time     #<-----importing the time module to use the time.sleep() for pauses

# Function to validate if a string is a valid float number
def validate_number(text):
    #<-----Empty string check
    if text == "":
        return False
    
    #<-----Handle optional minus sign at the start
    start_index = 0
    if text[0] == "-":
        start_index = 1
       #<-----If the string was JUST "-", reject it
        if len(text) == 1:
            return False

    #<-----Reject numbers starting or ending directly with a dot (e.g. ".5" or "5.")
    if text[start_index] == "." or text[-1] == ".":
        return False

    #<-----Check remaining characters and count dots
    dot_count = 0
    for i in range(start_index, len(text)):
        char = text[i]
        
        if char == ".":
            dot_count += 1
            if dot_count > 1:
                return False  #<-----More than one dot
        elif char not in "0123456789":
            return False  #<-----Contains letters or symbols

    return True


program = True  #<-----boolean variable to control the main loop

while program:  #<-----main loop to manage the main menu
    print("\n" + "="*20)
    print("Welcome to the one for all multi-tool.")
    print("="*20)
    choice = input("choose a function from 1-8:\n" + "="*20 + "\n1- Calculator.\n2- Temperature converter.\n3- Distance converter.\n4- Weight converter.\n5- Time Converter.\n6- Currency Converter.\n7- Data Storage Converter.\n8- Exit\nChoice: ")  #<-----take user's choice as a string to avoid input errors

    if choice not in ["1", "2", "3", "4", "5", "6", "7", "8"]:   #<-----check for valid input by white listing the wanted strings
        print("Error: Invalid choice, Please enter a number from 1-8: ")
        time.sleep(1)   #<-----as noticed the code uses the sleep function to make the outputs easier for the user to read
        continue    #<-----if the user's input wasn't in the whitelist the code starts from the nearest loop, which is the while program loop

    #VV==========1. simple calculator tool==========VV
    if choice == "1":   #<-----if condition to start the simple calculator tool
        calc_tool = True    #<-----boolean variable to control the main loop for the calculator
        while calc_tool:    #<-----the main loop for the calculator tool
            print("\n" + "="*15)
            print("You have chosen the Simple Calculator tool.")
            print("="*15)
            time.sleep(1)

            calc_choice = input("Select an operation:\n1- Addition (+)\n2- Subtraction (-)\n3- Multiplication (*)\n4- Division (/)\n5- Back\nChoice: ")   #<-----user operation choice as a string

            if calc_choice not in ["1", "2", "3", "4", "5", "+", "-", "*", "/"]:   #<-----whitelist validation method to avoid choice errors
                print("Error: Invalid choice, Please enter a number from 1-5.")
                time.sleep(1)
                continue    #<-----returns to ask for operation input again

            if calc_choice == "5":  #<-----if condition to go back to main program menu
                print("Returning to main menu...")
                time.sleep(1)
                calc_tool = False   #<-----sets boolean to false so it exits this tool's loop
                continue

            go_back = False #<-----variable to handle back option during number entry

            # Input validation loop for the FIRST number using def function
            while True:
                num1_input = input("Enter first number (or 'back' to return): ")   #<-----string input to prevent crash
                if num1_input == "back":    #<-----back option check
                    go_back = True
                    break

                if not validate_number(num1_input):   #<-----calling the def function
                    print("Error: Please enter a valid number without letters.")
                    time.sleep(1)
                    continue    #<-----re-prompts for the first number

                num1 = float(num1_input)   #<-----safe conversion after validation
                break

            if go_back:
                continue

            # Input validation loop for the SECOND number using def function
            while True:
                num2_input = input("Enter second number (or 'back' to return): ")
                if num2_input == "back":
                    go_back = True
                    break

                if not validate_number(num2_input):   #<-----calling the def function
                    print("Error: Please enter a valid number without letters.")
                    time.sleep(1)
                    continue

                num2 = float(num2_input)

                # Special math validation: Check for Division by Zero
                if calc_choice in ["4", "/"] and num2 == 0:
                    print("Error: Division by zero is not allowed! Please enter a number greater than 0.")
                    time.sleep(1)
                    continue

                break

            if go_back:
                continue

            # Performing Calculations
            if calc_choice in ["1", "+"]:
                result = num1 + num2
                print(f"\nResult: {num1} + {num2} = {result}")
            elif calc_choice in ["2", "-"]:
                result = num1 - num2
                print(f"\nResult: {num1} - {num2} = {result}")
            elif calc_choice in ["3", "*"]:
                result = num1 * num2
                print(f"\nResult: {num1} * {num2} = {result}")
            elif calc_choice in ["4", "/"]:
                result = num1 / num2
                print(f"\nResult: {num1} / {num2} = {result}")

            time.sleep(1)
            print("Returning to calculator menu...")
            time.sleep(1)

    #VV==========2. temperature converter==========VV
    elif choice == "2":
        temp_tool = True #boolean variable to control the loop for temperature tool
        while temp_tool: #main loop for temperature tool
            print("\n****Temperature Converter****") 
            print("1- Celsius to Fahrenheit") #first conversion option
            print("2- Fahrenheit to Celsius") #second conversion option
            print("3- Back") #third choice to return to main menu
            temp_choice = input("Enter Your Choice (1-3): ") #user choice

            if temp_choice not in ["1", "2", "3"]: #check valid menu choice
                print("Invalid Choice. Please Enter 1, 2, or 3.") #display error message
                time.sleep(1)
                continue

            if temp_choice == "3": #if condition to go back to main menu
                print("Returning to main menu...")
                time.sleep(1)
                temp_tool = False #sets boolean to false to exit tool loop
                continue

            go_back = False #variable to handle step back feature

            while True:
                temp_input = input("Enter Temperature (or 'back' to return): ") #user enters temperature input
                if temp_input == "back": #check if user wants to go back
                    go_back = True
                    break

                if not validate_number(temp_input):   #<-----calling the def function
                    print("Invalid input. Please enter a valid number.")
                    time.sleep(1)
                    continue
                temp = float(temp_input)
                break

            if go_back:
                continue

            if temp_choice == "1": #first condition
                converted_temp = (temp * 9/5) + 32 #convert to Fahrenheit
                print(f"{temp}째C converted to Fahrenheit is {converted_temp}째F") #display result
                time.sleep(1)

            elif temp_choice == "2": #second condition
                converted_temp = (temp - 32) * 5/9 #convert to Celsius
                print(f"{temp}째F converted to Celsius is {converted_temp}째C") #display result
                time.sleep(1)

    #VV==========3. distance converter==========VV
    elif choice == "3":
        dist_tool = True #a boolean variable to manage the main loop for the distance converter
        while dist_tool: #a loop to manage the distance converter tool menu
            cm , metre , kilometre = 1 , 100 , 100000 #correcting mathematical ratio so 1 km equals 100,000 cm
            print("\n---distance conversion tool---") #tool name
            print("choose your first distance unit") #a string giving the instruction to choose the first unit
            print("1-Centimetre ") #the Centimetre choice
            print("2-Metre") #the Metre choice
            print("3-Kilometre") #the Kilometre choice
            print("4-Back") #the Back choice to return to main menu

            unit1_input = input("what's your choice? : ") #a variable for the user to enter the desired unit 
            if unit1_input not in ["1", "2", "3", "4"]:
                print("Invalid unit choice. Try again.")
                time.sleep(1)
                continue

            if unit1_input == "4": #if condition to return to the main program menu
                print("Returning to main menu...")
                time.sleep(1)
                dist_tool = False #setting boolean to false to exit the distance tool loop
                continue

            unit1 = int(unit1_input)
            go_back = False #a variable that we will use to add a back option in the distance input field

            while True:
                dist_input = input("what's the distance? (or 'back' to return): ") #a variable for the user to enter the desired amount of the chosen unit
                if dist_input == "back": #a back option to avoid closing the whole program
                    go_back = True
                    break

                if not validate_number(dist_input):   #<-----calling the def function
                    print("Error: Please enter a valid distance number.")
                    time.sleep(1)
                    continue
                distance = float(dist_input)
                break

            if go_back:
                continue

            #using the basic values for mathematical operations

            if unit1 == 1: #if the chosen unit is centimetre
                distance_amount =  distance * cm #make a new variable consisting of the chosen amount multiplied by the unit's value
            elif unit1 == 2: #if the chosen unit is metre
                distance_amount = distance * metre #make a new variable consisting of the chosen amount multiplied by the unit's value
            elif unit1 == 3: #if the chosen unit is kilometre
                distance_amount = distance * kilometre #make a new variable consisting of the chosen amount multiplied by the unit's value

            while True: #a loop to ensure valid input for the second unit choice
                print("\nchoose your second distance unit") #a list containing the second unit to choose
                print("1-Centimetre") #the Centimetre choice
                print("2-Metre") #the Metre choice
                print("3-Kilometre") #the Kilometre choice
                print("4-Back") #the Back choice option
                unit2_input = input("what's your choice? : ") #a string giving the instruction to choose the second unit

                if unit2_input not in ["1", "2", "3", "4"]:
                    print("Invalid unit choice. Try again.")
                    time.sleep(1)
                    continue
                break

            if unit2_input == "4": #if back is selected return to unit selection
                continue

            unit2 = int(unit2_input)

            if unit2 == 1: #if the chosen unit is Centimetre
                result = distance_amount / cm #use the variable made and divide it using the unit's original value
                name = "Centimetres" #if it's chosen and the mathematical operation is done, create a variable consisting of the unit's actual name
            elif unit2 == 2: #if the chosen unit is Metre
                result = distance_amount / metre #use the variable made and divide it using the unit's original value
                name = "Metres" #if it's chosen and the mathematical operation is done, create a variable consisting of the unit's actual name
            elif unit2 == 3: #if the chosen unit is Kilometre
                result = distance_amount / kilometre #use the variable made and divide it using the unit's original value
                name = "Kilometres" #if it's chosen and the mathematical operation is done, create a variable consisting of the unit's actual name

            print(f"\nthe result is {result} {name}")  #after a successful operation print the two variables created in the if function, the result and the name
            time.sleep(1)

    #VV==========4. weight converter==========VV
    elif choice == "4":
        weight_tool = True #a boolean variable to manage the weight tool loop
        while weight_tool: #a loop to manage the weight converter tool
            gram , kg , ton = 1 , 1000 , 1000000 #making variables and assigning values for mathematical operations
            print("\n---Weight conversion tool---") #tool name
            print("choose your first weight measurement") #a string giving the instruction to choose the first unit
            print("1-Gram") #the gram choice
            print("2-Kilogram") #the kilogram choice
            print("3-Ton") #the ton choice
            print("4-Back") #the back option choice

            weight1_input = input("what's your choice? : ") #a variable for the user to enter the desired unit 
            if weight1_input not in ["1", "2", "3", "4"]:
                print("Invalid choice. Try again.")
                time.sleep(1)
                continue

            if weight1_input == "4": #if condition to return to the main menu
                print("Returning to main menu...")
                time.sleep(1)
                weight_tool = False #set boolean to false to exit the weight tool loop
                continue

            weight1 = int(weight1_input)
            go_back = False #a variable to handle returning back step during amount input

            while True:
                amt_input = input("what's the weight measurement? (or 'back' to return): ") ##a variable for the user to enter the desired amount of the chosen unit
                if amt_input == "back": #a back option to avoid closing the whole program
                    go_back = True
                    break

                if not validate_number(amt_input):   #<-----calling the def function
                    print("Error: Please enter a valid weight amount.")
                    time.sleep(1)
                    continue
                amount = float(amt_input)
                break

            if go_back:
                continue

            #using the basic values for mathematical operations

            if weight1 == 1: #if the chosen unit is gram
                amount_in_gram =  amount * gram #make a new variable consisting of the chosen amount multiplied by the unit's value
            elif weight1 == 2: #if the chosen unit is kilogram
                amount_in_gram = amount * kg #make a new variable consisting of the chosen amount multiplied by the unit's value
            elif weight1 == 3: #if the chosen unit is ton
                amount_in_gram = amount * ton #make a new variable consisting of the chosen amount multiplied by the unit's value

            while True: #a loop to manage second unit choice
                print("\nchoose your second weight measurement") #a list containing the second unit to choose
                print("1-Gram") #the gram choice
                print("2-Kilogram") #the kilogram choice
                print("3-Ton") #the ton choice
                print("4-Back") #the back option choice
                weight2_input = input("what's your choice? : ") #a string giving the instruction to choose the second unit

                if weight2_input not in ["1", "2", "3", "4"]:
                    print("Invalid choice. Try again.")
                    time.sleep(1)
                    continue
                break

            if weight2_input == "4": #if back choice selected return to first unit selection
                continue

            weight2 = int(weight2_input)

            if weight2 == 1: #if the chosen unit is gram
                result = amount_in_gram / gram #use the variable made and divide it using the unit's original value
                name = "Grams" #if it's chosen and the mathematical operation is done, create a variable consisting of a string
            elif weight2 == 2: #if the chosen unit is kilogram
                result = amount_in_gram / kg #use the variable made and divide it using the unit's original value
                name = "Kilograms" #if it's chosen and the mathematical operation is done, create a variable consisting of a string
            elif weight2 == 3: #if the chosen unit is ton
                result = amount_in_gram / ton #use the variable made and divide it using the unit's original value
                name = "Tons" #if it's chosen and the mathematical operation is done, create a variable consisting of a string

            print(f"\nthe result is {result} {name}")  #after everything print the result the name
            time.sleep(1)

    #VV==========5. time converter==========VV
    elif choice == "5":
        time_tool = True #boolean variable for time tool loop
        while time_tool: #main loop for time converter
            print("\n---Time Converter---")
            print("1- Convert Hours to Minutes")
            print("2- Back")
            time_choice = input("Choice: ")

            if time_choice not in ["1", "2"]:
                print("Error: Invalid choice. Choose 1 or 2.")
                time.sleep(1)
                continue

            if time_choice == "2": #if choice is back return to main menu
                print("Returning to main menu...")
                time.sleep(1)
                time_tool = False #set loop boolean to false
                continue

            go_back = False #variable for back feature

            while True:
                hours_input = input("enter the number of hours (or 'back' to return): ") #enter the number the user chose
                if hours_input == "back": #check if user wants to go back
                    go_back = True
                    break

                if not validate_number(hours_input):   #<-----calling the def function
                    print("Error: Please enter a valid number of hours.")
                    time.sleep(1)
                    continue
                Hours = float(hours_input)
                break

            if go_back:
                continue

            Minutes = Hours * 60 #convert hours to minutes
            print("Minutes = ", Minutes) #display the result
            time.sleep(1)

    #VV==========6. currency convertion tool==========VV
    elif choice == "6":   #<-----if condition to start the currency convertion tool
        convert_tool = True #<-----boolean variable to control the main loop for the curreny tool
        while convert_tool: #<-----the main loop for the curreny tool
            print("="*15)
            print("You have chosen the currency converter tool.")
            print("="*15)
            print("Openning tool...")
            print("="*15)
            time.sleep(1.5) #<-----sleep for easier reading

            currency_choice = input("What currency do you wish to convert from?\n1- USD\n2- EGP\n3- EUR\n4- BTC\n5- Back\nChoice: ")    #<-----asking the user for the convertion choice, input is string to help avoid input errors

            if currency_choice not in ["1", "2", "3", "4", "5"]:    #<-----the same input validation method from above
                print("Error: Invalid choice, Please enter a number from 1-5.")
                time.sleep(1)
                continue    #<-----this ensures the code goes back to ask for input again if it was invalid

            if currency_choice == "5":  #<-----if condition to go back to the main program menu
                print("Returning to main menu...")
                time.sleep(1.5)
                convert_tool = False    #<-----this sets the main currency tool boolean to false so when we execute the continue it goes to the main while loop not the one with the convert_tool variable since it is now false
                continue
            go_back = False #<-----a variable that we will use to add a back option in the amount input field

            while True: #<-----this loop asks for the curreny value, it uses the true as a loop condition since it is gonna be ended with a break
                currency_amount = input("How much? (back) to go back a step: ")  #<-----here we use the same string input method to avoid errors
                if currency_amount == "back":   #<-----a back option to avoid closing the whole program
                    go_back = True  #<----- setting the variable to true so we can break using it
                    break
                
                if not validate_number(currency_amount):   #<-----calling the def function
                    print("Error: please enter valid numbers and no letters are allowed")   #<-----prompting user if input is invalid
                    time.sleep(1)
                    continue    #<-----sends user back to enter input again

                currency_amount = float(currency_amount)    #<-----convert string input to float format
                break
            if go_back:
                continue
            #USD conversion
            if currency_choice == "1":  #<-----this is the first if condition for the convertion choices, it is still built on the same string input method
                print("Now converting from USD.")
                time.sleep(1)

                while True: #<-----the convertion loop for the first choice to convert from USD
                    currency_to_convert = input("What currency do you wish to convert to?\n1- EGP\n2- EUR\n3- BTC\n4- Back\nChoice: ")  #<-----using the same string input validation as above
                    if currency_to_convert not in ["1", "2", "3", "4"]:
                        print("Error: invalid choice, Choose from 1-4.")
                        continue
                    break

                if currency_to_convert == "1":  #<-----this is the if condition for the first convertion to EGP inside the USD part
                    converted = currency_amount*50.67   #<-----mathematical converstion from USD to EGP
                    print(f"{currency_amount} USD are {converted} EGP") #<-----print statement for the output
                    time.sleep(0.5)
                    print("returning to the tool menu") #<-----stating that you will return to the tool menu to choose currencies again, this will happen because of the while lloop above
                    time.sleep(1)

                elif currency_to_convert == "2":    #<-----this is the if condition for the secon convertion to EUR inside the USD part
                    converted = currency_amount*0.88
                    print(f"{currency_amount} USD are {converted} EUR") #<-----same functions as above but defferent math
                    time.sleep(0.5)
                    print("returning to the tool menu")
                    time.sleep(1)

                elif currency_to_convert == "3":    #<-----same here too
                    converted = currency_amount*0.000016
                    print(f"{currency_amount} USD are {converted} BTC")
                    time.sleep(0.5)
                    print("returning to the tool menu")
                    time.sleep(1)

                elif currency_to_convert == "4":    #<-----if the "4- back" choice was chosen it goes to the previous loop to the tool main menu
                    continue
            #EGP conversion
            elif currency_choice == "2":    #<-----elif to check for the other choices, other functions are the same
                print("Now converting from EGP.")
                time.sleep(1)

                while True:
                    currency_to_convert = input("What currency do you wish to convert to?\n1- USD\n2- EUR\n3- BTC\n4- Back\nChoice: ")
                    if currency_to_convert not in ["1", "2", "3", "4"]:
                        print("Error: invalid choice, Choose from 1-4.")
                        continue
                    break

                if currency_to_convert == "1":
                    converted = currency_amount*0.020
                    print(f"{currency_amount} EGP are {converted} USD")
                    time.sleep(0.5)
                    print("returning to the tool menu")
                    time.sleep(1)

                elif currency_to_convert == "2":
                    converted = currency_amount*0.017
                    print(f"{currency_amount} EGP are {converted} EUR")
                    time.sleep(0.5)
                    print("returning to the tool menu")
                    time.sleep(1)

                elif currency_to_convert == "3":
                    converted = currency_amount*0.0000003071
                    print(f"{currency_amount} EGP are {converted} BTC")
                    time.sleep(0.5)
                    print("returning to the tool menu")
                    time.sleep(1)

                elif currency_to_convert == "4":
                    continue
            #EUR conversion
            elif currency_choice == "3":
                print("Now converting from EUR.")
                time.sleep(1)

                while True:
                    currency_to_convert = input("What currency do you wish to convert to?\n1- USD\n2- EGP\n3- BTC\n4- Back\nChoice: ")
                    if currency_to_convert not in ["1", "2", "3", "4"]:
                        print("Error: invalid choice, Choose from 1-4.")
                        continue
                    break

                if currency_to_convert == "1":
                    converted = currency_amount*1.14
                    print(f"{currency_amount} EUR are {converted} USD")
                    time.sleep(0.5)
                    print("returning to the tool menu")
                    time.sleep(1)

                elif currency_to_convert == "2":
                    converted = currency_amount*57.67
                    print(f"{currency_amount} EUR are {converted} EGP")
                    time.sleep(0.5)
                    print("returning to the tool menu")
                    time.sleep(1)

                elif currency_to_convert == "3":
                    converted = currency_amount*0.000018
                    print(f"{currency_amount} EUR are {converted} BTC")
                    time.sleep(0.5)
                    print("returning to the tool menu")
                    time.sleep(1)

                elif currency_to_convert == "4":
                    continue
            #BTC conversion
            elif currency_choice == "4":
                print("Now converting from BTC.")
                time.sleep(1)

                while True:
                    currency_to_convert = input("What currency do you wish to convert to?\n1- USD\n2- EUR\n3- EGP\n4- Back\nChoice: ")
                    if currency_to_convert not in ["1", "2", "3", "4"]:
                        print("Error: Invalid choice. Choose from 1-4.")
                        continue
                    break

                if currency_to_convert == "1":
                    converted = currency_amount*64218.67
                    print(f"{currency_amount} BTC are {converted} USD")
                    time.sleep(0.5)
                    print("returning to the tool menu")
                    time.sleep(1)

                elif currency_to_convert == "2":
                    converted = currency_amount*56441.67
                    print(f"{currency_amount} BTC are {converted} EUR")
                    time.sleep(0.5)
                    print("returning to the tool menu")
                    time.sleep(1)

                elif currency_to_convert == "3":
                    converted = currency_amount*3259082.67
                    print(f"{currency_amount} BTC are {converted} EGP")
                    time.sleep(0.5)
                    print("returning to the tool menu")
                    time.sleep(1)

                elif currency_to_convert == "4":
                    continue

    #VV==========7. Data storage converter==========VV
    elif choice == "7":
        storage_tool = True  # storage tool loop flag
        while storage_tool:  # main storage tool loop
            print("\n=== Data Storage Converter ===")  # Show program title
            print("Choose first unit:")  # first menu
            print("1. Byte")  # Byte option
            print("2. Kilobyte")  # KB option
            print("3. Megabyte")  # MB option
            print("4. Gigabyte")  # GB option
            print("5. Terabyte")  # TB option
            print("6. Back")  # Back option

            unit1_input = input("Enter choice: ")  # Get first unit
            if unit1_input not in ["1", "2", "3", "4", "5", "6"]:
                print("Invalid choice. Try again.")
                time.sleep(1)
                continue

            if unit1_input == "6":  # Check back to main menu
                print("Returning to main menu...")
                time.sleep(1)
                storage_tool = False  # Exit tool loop
                continue

            unit1 = int(unit1_input)
            go_back = False  # Back flag for input

            while True:
                num_input = input("Enter number (or 'back' to return): ")  # Get conversion value
                if num_input == "back":  # Check if back typed
                    go_back = True
                    break

                if not validate_number(num_input):   #<-----calling the def function
                    print("Error: Please enter a valid number.")
                    time.sleep(1)
                    continue
                number = float(num_input)
                break

            if go_back:
                continue

            while True:  # loop for second unit menu selection
                print("\nChoose second unit:")  # second menu
                if unit1 != 1:  # Check not Byte
                    print("1. Byte")  # Show Byte

                if unit1 != 2:  # Check not KB
                    print("2. Kilobyte")  # Show KB

                if unit1 != 3:  # Check not MB
                    print("3. Megabyte")  # Show MB

                if unit1 != 4:  # Check not GB
                    print("4. Gigabyte")  # Show GB

                if unit1 != 5:  # Check not TB
                    print("5. Terabyte")  # Show TB
                print("6. Back.")

                unit2_input = input("Enter choice: ")  # Get second unit
                if unit2_input not in ["1", "2", "3", "4", "5", "6"]:
                    print("Invalid choice. Try again.")
                    time.sleep(1)
                    continue
                break

            if unit2_input == "6":  # Check back option
                continue

            unit2 = int(unit2_input)

            # Convert input to base bytes using standard binary base (1024)
            if unit1 == 1:  # Byte selected
                bytes_val = number  # Keep bytes
            elif unit1 == 2:  # KB selected
                bytes_val = number * 1024  # Convert KB to bytes using 1024
            elif unit1 == 3:  # MB selected
                bytes_val = number * (1024 ** 2)  # Convert MB to bytes using 1024^2
            elif unit1 == 4:  # GB selected
                bytes_val = number * (1024 ** 3)  # Convert GB to bytes using 1024^3
            elif unit1 == 5:  # TB selected
                bytes_val = number * (1024 ** 4)  # Convert TB to bytes using 1024^4

            # Convert base bytes to target unit
            if unit2 == 1:  # Convert to Byte
                result = bytes_val  # Final bytes
            elif unit2 == 2:  # Convert to KB
                result = bytes_val / 1024  # Divide bytes by 1024
            elif unit2 == 3:  # Convert to MB
                result = bytes_val / (1024 ** 2)  # Divide bytes by 1024^2
            elif unit2 == 4:  # Convert to GB
                result = bytes_val / (1024 ** 3)  # Divide bytes by 1024^3
            elif unit2 == 5:  # Convert to TB
                result = bytes_val / (1024 ** 4)  # Divide bytes by 1024^4

            print("Result =", result)  # Show result
            time.sleep(1)

    #VV==========8. Exit Option==========VV
    elif choice == "8":   #<-----if condition for the exit option to close the main program
        print("Exiting program. goodbye.")
        break
