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

def remove_from_excel(name,number):
    filename = "contact-logs.xlsx"

    wb = openpyxl.load_workbook(filename)
    sheet = wb.active

    found = False
    for row_index , row in enumerate(sheet.iter_rows(min_row=2,values_only=True),start=2):
        current_name , current_phone = row[0] , row[1]

        if str(current_name).strip() == name.strip() and str(current_phone).strip() == number.strip():
            sheet.delete_rows(row_index)
            found = True
            print(f"Removed {name} and {number} for the excel sheet!!")
            break

    if not found:
        print("No matching contact found.")

    wb.save(filename)


name = input("Enter the name that you want to save/remove: ")
number = input("Enter the number that you want to save/remove: ")

#Function to check whethe the input number is valid for a phone number.
check_num(number)

save_or_rem = input("Do you want to save or remove a contact? (Y/N): ")

if (save_or_rem.capitalize()=="Y") or (save_or_rem.capitalize()=="YES"):
    #Function to add name and contact to excel sheet.
    add_to_excel(name,number)
elif (save_or_rem.capitalize()=="N") or (save_or_rem.capitalize()=="NO"):
    #Function to remove name and contact from excel sheet.
    remove_from_excel(name,number)
