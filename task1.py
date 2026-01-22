# This program prints user details using variables and user input

# Import datetime module to get today's date
import datetime

# Taking user input for name
name = input("Enter your name: ")

# Taking user input for internship role
role = input("Enter your internship role: ")

# Getting today's date
today_date = datetime.date.today()

# Printing the output
print("\n--- Internship Details ---")
print("Name:", name)
print("Role:", role)
print("Date:", today_date)
