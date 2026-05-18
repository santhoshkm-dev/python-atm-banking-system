#Creating atm module using "file exception method".
print("Welcome to the ATM.")
try:
    accid = int(input("please Enter your account id: ")) #creating account number entry.
    if accid == 12345:
           print("Welcome to your account.")
    elif accid == 54321:
           print("Welcome to your account.")
    elif accid == 67890:
           print("Welcome to your account.")
    else:
           print("Invalid account id. Please try again.")
except ValueError:
    print("Invalid input. Please enter a valid account id.")
else:
    print("Verified") 

try:
    pin = int(input("Enter your pin: ")) #creating pin code entry
    if pin == 1234 and accid == 12345:
           print("Pin accepted. You can proceed with your transactions.")
    elif pin == 4321 and accid == 54321:
           print("Pin accepted. You can proceed with your transactions.")
    elif pin == 5678 and accid == 67890:
           print("Pin accepted. You can proceed with your transactions.")
    else:
           print("Invalid pin. Please try again.")
except ValueError:
    print("Invalid input. Please enter a valid pin.")
else:
    print("Authentication successful. You can proceed with your transactions.")

try:
        amount = float(input("Enter the amount to withdraw: ")) #creating amount input.
        if amount > 0 and amount <= 1000:
            print("You have withdrawn $", amount)
        elif amount > 1000:
            print("Insufficient funds. Please enter a smaller amount.")
        else:
            print("Invalid amount. Please enter a positive number.")
except ValueError:
    print("Please enter valid numeric amount.")

try:
    ask_balance = input("Do you want to check your balance? (yes/no): ") #Creating balance enquiry.
    if ask_balance.lower() == "yes" and (
          accid == 12345 or 
          accid == 54321 or 
          accid == 67890
    ):
        print("Your current balance is $5000.")
    elif ask_balance.lower() == "no":
        print("Thank you for using our ATM. Have a great day!")
    else:
        print("Invalid input id wrong. Please enter 'yes' or 'no'.")
except:
    print("Invalid input. Please enter 'yes' or 'no'.")
else:
    print("exiting........")  #exiting.