# Cat Store Database
import pandas as pd
import matplotlib.pyplot as plt
import uuid


# All data will be connect to postgreSQL(Maybe)

# Data that is on the txt file will be used as our DataFrame to analyze the charts.
# All purchases and customers info will go to a txt file
# There will be three different files: Customer, Purchase, Order

# The categories for these labels:
# Customers: First Name, Last Name, Customer ID, Email, Address, Phone Number
# Purchase: Order ID, Item, Price, Quantity, Type of Item
# Order: Order ID, Address, Time of purchase



# Add the colunms for the files

# colunms for Customer.txt

columns = ["First_Name","Last_Name","Customer_ID","Email","Password","Address","State","Zip_Code","Phone_Number"]
with open('Customer.txt', 'w') as file:
    file.write(",".join(columns)+ '\n')

# colunms for Purchase.txt 

columns = ["Order_ID","Item","Price","Quantity","Product_Type"]
with open('Purchase.txt', 'w') as file:
    file.write(",".join(columns)+ '\n')


# colunms for Order.txt
columns = ["Order_ID","Customer_ID","Address","Purchase_Date"]
with open('Orders.txt', 'w') as file:
    file.write(",".join(columns)+ '\n')


# colunms for cart.txt
columns = ["Product","Total Price","Quantity","Customer_ID"]
with open('cart.txt','w') as file:
    file.write(",".join(columns)+ '\n')


