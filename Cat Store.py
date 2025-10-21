# Cat Store

# This will be where the user purchases the items and adds their info
# Any orders they make will go to another file which is the database
# All purchases and customers info will go to a txt file
# There will be three different files: Customer, Purchase, Order

import uuid # For different IDs per customer
import re
import numpy as np
import pandas as pd


# Create indexes to add our info properly
with open("Customer.txt",'r') as file:
    lines = file.readline()

if lines.strip() == "":
    print("File is empty")

header = [h.strip() for h in lines.strip().split(',')]

df = pd.read_csv("Customer.txt")
nums = np.array(df)


def registration():
    while True:
        # Registration(First Name, Last Name, Address, Email, Phone Number, Password)
            while True:
                f_name = (input("First Name: "))
                if not f_name.isalpha():
                    print("Characters only.")
                    continue
                else:
                    break
            while True:
                l_name = (input("Last Name: "))
                if not l_name.isalpha():
                    print("Characters only.")
                    continue
                else:
                    break
    
            while True:
                e = ('@gmail.com','@outlook.com','@live.com','@yahoo.com','@icloud.com')
                email = input("Enter your email: ")
                if not email.endswith(e):
                    print("Invalid Email!")
                    continue
                if email.index('@') == 0:
                    print("Invalid Email!")
                    continue
                else:
                    break
            while True:
                password = input("Enter New Password: ")
                length = len(password)
                if length != 10:
                    print("Must have at least 10 characters.")
                    continue
                else:
                    break
            while True:
                n = ('0','1','2','3','4','5','6','7','8','9')
                address = input("Address: ") # Must start with numbers then string to be accepeted
                if not address.startswith(n):
                    print("Invalid Address")
                    continue
                else:
                    break

            while True:
                state = input("State: ")
                states = (
    "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA",
    "HI", "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD",
    "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ",
    "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC",
    "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY"
)
                if not state.upper().endswith(states):
                    print("Invalid!")
                    continue
                else:
                    break

            while True:
                zip_code = input("Enter Zip-Code: ")
                pattern = r'^(\d{5}|\d{5}[- ]?\d{4})$'
                if not bool(re.match(pattern, zip_code)):
                    print("Invalid Zip-Code!")
                    continue
                else:
                    break
    
            while True:
                phone = input("Phone Number: ") # Numbers only. 10 digits only
                cleaned = re.sub(r'\D', '', phone) 
                if not cleaned or len(cleaned) != 10:
                    print("Invalid Number")
                    continue
                else:
                    break

            Customer_Id = id(uuid.uuid4()) # Adding ID
            # Info from registration is transfered to the database
            with open("Customer.txt", 'a+') as file:
                file.write(f"{f_name},{l_name},{Customer_Id},{email},{password},{address},{state},{zip_code},{phone}\n")
                # index = [0,1,2,3,4,5,6,7]
            break

def login(df):
    while True:
        user_e = input("Email: ")
        if user_e.lower() == 'exit':
            return None
        found = False
        col_email = df['Email']
        rows = len(df.index)
        row_idx = None
        for i in range(rows):
            if col_email[i] == user_e:
                print("Valid")
                found = True
                row_idx = i
                break
        if not found:
                print("Email doesn't exist.")
                continue

        while True:
            pass_ = input("Password: ")
            if pass_.lower() == 'exit':
                return None
            
            if df.at[row_idx, 'Password'] == pass_:
                print("Valid — login successful.")
                return row_idx
            else:
                print("Invalid Password.")
                continue

# Store Menu 


# Food Section
def food():
    
    print("\nFood Section\n------------------------\n1) Bag of Cat Food - $14.99" \
    "\n2) Treats - $8.99\n3) Canned Tuna - $5.99\n0) Back")
    option = input("\n Select Your Options: ")
   
    if option == '1':
            Quantity = input("\nHow much will you like to purchase?\nQuantity: ")
            while True:
                if not Quantity.isnumeric():
                    print("Enter a integer: ")
                    continue
                else:
                    break
            total = float(14.99 * int(Quantity))
            print("\nYou're total is $",total)
            while True:
                add_cart = input("\nWould you like to add this to cart?\nOption(Y or N): ").strip()
                if add_cart == 'y'.lower():
                    break
                elif add_cart == 'n'.lower():
                    return food()
                else:
                    print("Please select Either (Y)es or (N)o.")
                    continue
    elif option == '2':
            Quantity = input("\nHow much will you like to purchase?\nQuantity: ")
            while True:
                if not Quantity.isnumeric():
                    print("Enter a integer: ")
                    continue
                else:
                    break
            total = float(8.99 * int(Quantity))
            print("\nYou're total is $",total)
            while True:
                add_cart = input("\nWould you like to add this to cart?\nOption(Y or N): ").strip()
                if add_cart == 'y'.lower():
                
                    break
                elif add_cart == 'n'.lower():
                    return food()
                else:
                    print("Please select Either (Y)es or (N)o.")
                    continue
    elif option == '3':
            Quantity = input("\nHow much will you like to purchase?\nQuantity: ")
            while True:
                if not Quantity.isnumeric():
                    print("Enter a integer: ")
                    continue
                else:
                    break
            total = float(5.99 * int(Quantity))
            print("\nYou're total is $",total)
            while True:
                add_cart = input("\nWould you like to add this to cart?\nOption(Y or N): ").strip()
                if add_cart == 'y'.lower():
                
                    break
                elif add_cart == 'n'.lower():
                    return food()
                else:
                    print("Please select Either (Y)es or (N)o.")
                    continue
    elif option == '0':
            return None
    else:
        print("\nSelect from the following options.")
        
# Accessories
def accessories():
    
    print("\Accessories Section\n------------------------\n1) Fuzzy Mouse - $3.99\n2) Cat Bed - $9.99\n3) Cat Bowl - $4.99\n4) Collar - 5.99\n5) Scratching Post - 14.99\n0) Back")
    option = input("\n Select Your Options: ")
    if option == '1':
            Quantity = input("\nHow much will you like to purchase?\nQuantity: ")
            while True:
                if not Quantity.isnumeric():
                    print("Enter a integer: ")
                    continue
                else:
                    break
            total = float(3.99 * int(Quantity))
            print("\nYou're total is $",total)
            while True:
                add_cart = input("\nWould you like to add this to cart?\nOption(Y or N): ").strip()
                if add_cart == 'y'.lower():
                    break
                elif add_cart == 'n'.lower():
                    return accessories()
                else:
                    print("Please select Either (Y)es or (N)o.")
                    continue
    elif option == '2':
            Quantity = input("\nHow much will you like to purchase?\nQuantity: ")
            while True:
                if not Quantity.isnumeric():
                    print("Enter a integer: ")
                    continue
                else:
                    break
            total = float(9.99 * int(Quantity))
            print("\nYou're total is $",total)
            while True:
                add_cart = input("\nWould you like to add this to cart?\nOption(Y or N): ").strip()
                if add_cart == 'y'.lower():
                
                    break
                elif add_cart == 'n'.lower():
                    return accessories()
                else:
                    print("Please select Either (Y)es or (N)o.")
                    continue
    elif option == '3':
            Quantity = input("\nHow much will you like to purchase?\nQuantity: ")
            while True:
                if not Quantity.isnumeric():
                    print("Enter a integer: ")
                    continue
                else:
                    break
            total = float(4.99 * int(Quantity))
            print("\nYou're total is $",total)
            while True:
                add_cart = input("\nWould you like to add this to cart?\nOption(Y or N): ").strip()
                if add_cart == 'y'.lower():
                
                    break
                elif add_cart == 'n'.lower():
                    return accessories()
                else:
                    print("Please select Either (Y)es or (N)o.")
                    continue
    elif option == '4':
            Quantity = input("\nHow much will you like to purchase?\nQuantity: ")
            while True:
                if not Quantity.isnumeric():
                    print("Enter a integer: ")
                    continue
                else:
                    break
            total = float(5.99 * int(Quantity))
            print("\nYou're total is $",total)
            while True:
                add_cart = input("\nWould you like to add this to cart?\nOption(Y or N): ").strip()
                if add_cart == 'y'.lower():
                
                    break
                elif add_cart == 'n'.lower():
                    return accessories()
                else:
                    print("Please select Either (Y)es or (N)o.")
                    continue
    elif option == '5':
            Quantity = input("\nHow much will you like to purchase?\nQuantity: ")
            while True:
                if not Quantity.isnumeric():
                    print("Enter a integer: ")
                    continue
                else:
                    break
            total = float(14.99 * int(Quantity))
            print("\nYou're total is $",total)
            while True:
                add_cart = input("\nWould you like to add this to cart?\nOption(Y or N): ").strip()
                if add_cart == 'y'.lower():
                
                    break
                elif add_cart == 'n'.lower():
                    return accessories()
                else:
                    print("Please select Either (Y)es or (N)o.")
                    continue
    elif option == '0':
            return None
    else:
        print("\nSelect from the following options.")

# Necessity
def necessity():
    print("\nNecessity Section\n------------------------\n1) Catnip - $6.99\n2) Litter Box- $12.99\n3) Bag of Litter - $15.99\n4) Carrier - $11.99\n0) Back")
    option = input("\n Select Your Options: ")
    if option == '1':
            Quantity = input("\nHow much will you like to purchase?\nQuantity: ")
            while True:
                if not Quantity.isnumeric():
                    print("Enter a integer: ")
                    continue
                else:
                    break
            total = float(6.99 * int(Quantity))
            print("\nYou're total is $",total)
            while True:
                add_cart = input("\nWould you like to add this to cart?\nOption(Y or N): ").strip()
                if add_cart == 'y'.lower():
                    break
                elif add_cart == 'n'.lower():
                    return accessories()
                else:
                    print("Please select Either (Y)es or (N)o.")
                    continue
    elif option == '2':
            Quantity = input("\nHow much will you like to purchase?\nQuantity: ")
            while True:
                if not Quantity.isnumeric():
                    print("Enter a integer: ")
                    continue
                else:
                    break
            total = float(12.99 * int(Quantity))
            print("\nYou're total is $",total)
            while True:
                add_cart = input("\nWould you like to add this to cart?\nOption(Y or N): ").strip()
                if add_cart == 'y'.lower():
                
                    break
                elif add_cart == 'n'.lower():
                    return accessories()
                else:
                    print("Please select Either (Y)es or (N)o.")
                    continue
    elif option == '3':
            Quantity = input("\nHow much will you like to purchase?\nQuantity: ")
            while True:
                if not Quantity.isnumeric():
                    print("Enter a integer: ")
                    continue
                else:
                    break
            total = float(15.99 * int(Quantity))
            print("\nYou're total is $",total)
            while True:
                add_cart = input("\nWould you like to add this to cart?\nOption(Y or N): ").strip()
                if add_cart == 'y'.lower():
                
                    break
                elif add_cart == 'n'.lower():
                    return accessories()
                else:
                    print("Please select Either (Y)es or (N)o.")
                    continue
    elif option == '4':
            Quantity = input("\nHow much will you like to purchase?\nQuantity: ")
            while True:
                if not Quantity.isnumeric():
                    print("Enter a integer: ")
                    continue
                else:
                    break
            total = float(11.99 * int(Quantity))
            print("\nYou're total is $",total)
            while True:
                add_cart = input("\nWould you like to add this to cart?\nOption(Y or N): ").strip()
                if add_cart == 'y'.lower():
                
                    break
                elif add_cart == 'n'.lower():
                    return accessories()
                else:
                    print("Please select Either (Y)es or (N)o.")
                    continue
    elif option == '0':
            return None
    else:
        print("\nSelect from the following options.")


def past_purchase():
    pass

def cart():
    pass
    

# Products
def products():
    while True:
        pd.read_csv("Customer.txt")
        print("------------------------")
        print("\n1) Food\n2) Accessories\n3) Necessity\n0) Back")
        option = input("\nSelect from the following category: ").strip()
        if option == '1':
            who = food()
            if who is None:
                continue
            cart()
            continue
        elif option =='2':
            who = accessories()
            if who is None:
                continue
            cart()
        elif option == '3':
            who = necessity()
            if who is None:
                continue

        elif option == '0':
            break
        else:
            print("\nSelect from the following options.")
            continue
            

def store_menu():
    print("\nWelcome to the Store!\n---------------------")
    while True:
        option = input("\n\n1) Products\n2) Cart\n3) Past Purchases\n0) Logout\n\nSelect your options: ").strip()
        if option == '1':
            products()
        elif option =='2':
            cart()
        elif option =='3':
            past_purchase()
        elif option == '0':
            break
        else:
            print("Please select from the following options.")
            continue


# Main Menu
print("\nWelcome to Kitty Korner!\n------------------------")
while True:
    options = input("\n\n0) Registration\n1) Login\n2) Exit\n\nSelect your Option: ").strip()
    if options == '0':
        registration()
# Login
        # To login, user has to input email and password
    elif options == '1':
        who = login(df)
        if who is None:
            continue
        store_menu()
        print
        continue
    # Exit
    elif options == '2':
        print("Goodbye")
        break
       
    else: 
        print("\nPick from the following options.")
        continue






