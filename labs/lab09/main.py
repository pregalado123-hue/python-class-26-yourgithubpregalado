# Name: Philip
# Course: CS 26
# Date: 2026-12-02
# Assignment: LAB 9
# Account Validation Program

def main():
# add a program title
    print("* *Account Validation Program * *")
    print()
    full_name = get_full_name()
    print()
    
    password = get_password()
    print()

    # Validate email address - must contain @ and end in . com
    email_address = get_email_address()

    # Validate phone number - must be 10 digits
    phone_number = get_phone_number()

    first_name = get_first_name(full_name)   
    print(f"Hi {first_name}, thanks for creating an account.")             
    print(f" We will text your confirmation code to this number: {phone_number}. Have a great day!")

def get_full_name():
    while True:
        name = input("Enter full name:       ").strip()
        if " " in name:
            return name
        else:
            print("You must enter your full name.")
    
def get_first_name(full_name):
    index1 = full_name.find(" ")
    first_name = full_name[:index1]
    return first_name
    
def get_password():
    while True:
        digit = False
        cap_letter = False
        password = input("Enter password:        ").strip()
        for char in password:
            if char.isdigit():
                digit = True
            elif char.isupper():
                cap_letter = True
        if digit == False or cap_letter == False or len(password) < 8:
            print(f"Password must be 8 characters or more \n"
                  f"with at least one digit and one uppercase letter.")
        else:
            return password
# Get a valid email address from the user
def get_email_address():
    while True:
        email = input("Enter email address:        ").strip()
        if "@" not in email or not email.endswith(".com"):
            print("Email must contain '@' and end with '.com'.")
        else:
            return email

# Get a valid phone number from the user
def get_phone_number():
    while True:
        phone = input("Enter phone number:        ").strip()
        phone_number = phone
        for char in " -().":
            phone_number = phone_number.replace(char, "")

        if len(phone_number) == 10 and phone_number.isdigit():
            return phone_number[:3] + "." + phone_number[3:6] + "." + phone_number[6:]

        print("Phone number must be 10 digits.")
if __name__ == "__main__":
    main()
