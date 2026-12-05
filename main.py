import openpyxl
import os

def check_num(num):
    if (len(num)>10) or (int(number)==True):
        raise ValueError("Invalid Input type!!")

def excel_design():
    pass

def add_to_excel(name,contact):
    filename = "contact-logs.xlsx"

    if os.path.exists(filename):
        wb = openpyxl.load_workbook(filename)
        sheet = wb.active
    else:
        wb = openpyxl.Workbook()
        sheet = wb.active
        sheet.title = "Contacts"
        sheet.append(["Name","Phone Number"])

    sheet.append([name,contact])
    wb.save(filename)
    print("Contact Saved!")


name = input("Enter the name that you want to save: ")
number = input("Enter the number that you want to save: ")

#Function to check whethe the input number is valid for a phone number.
check_num(number)

#Function to add name and contact to excel sheet.
add_to_excel(name,number)
