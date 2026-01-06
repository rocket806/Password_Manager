import json
import os

PASSWORDS = "passwords.json"
MASTER_JSON = "master.json"

def encrypt(text, shift=4):
    encrypted_text = ""
    for char in text:
        new_char_code = ord(char) + shift
        encrypted_text += chr(new_char_code)
    return encrypted_text 

def decrypt(text, shift=4):
    decrypted_text = ""
    for char in text:
        new_char_code = ord(char) - shift
        decrypted_text += chr(new_char_code)
    return decrypted_text 

# --- Master Password Setup ---
if not os.path.exists(MASTER_JSON):
    master_password = input("Set master password: ")
    initial_data = {"password": master_password}
    with open(MASTER_JSON, "w") as f:
        json.dump(initial_data, f, indent=4)
        print("The master password was saved successfully")
else:
    with open(MASTER_JSON, "r") as f:
        initial_data = json.load(f)
        master_password = initial_data["password"]
    print("You already set a master password.")

master_input = input("Enter your master password:  ")
if master_input == master_password:
    print("Access granted!")
    permission = True
else:
    print("Access denied!")
    permission = False

# --- Main Menu ---
while permission:
    print("\n---- PASSWORD MANAGER MENU ----")
    print("1. Secure a new password")
    print("2. Show all saved passwords")
    print("3. Exit")
    command = input("Write the number of your command (1/2/3):  ")

    if command == "1":
        # Load existing passwords so we don't lose them
        if os.path.exists(PASSWORDS):
            with open(PASSWORDS, "r") as f:
                all_passwords = json.load(f)
        else:
            all_passwords = {}

        website = input("Put your site name:  ")
        password = input("Enter the password:  ")
        
        # Encrypt and update the dictionary
        encrypted_pw = encrypt(password, shift=4)
        all_passwords[website] = encrypted_pw

        # Save the updated dictionary back to the file
        with open(PASSWORDS, "w") as f:
            json.dump(all_passwords, f, indent=4)
        print(f"Successfully secured password for {website}!")

    elif command == "2":
        if os.path.exists(PASSWORDS):
            with open(PASSWORDS, "r") as f:
                all_passwords = json.load(f)
            
            print("\n---- YOUR SECURED PASSWORDS ----")
            if not all_passwords:
                print("No passwords saved yet.")
            else:
                for site, enc_pw in all_passwords.items():
                    # Correctly decrypt and display each password
                    decrypted_pw = decrypt(enc_pw, shift=4)
                    print(f"Site: {site} | Password: {decrypted_pw}")
                
            print("============================")
            input("Press ENTER to return to the menu. ")
        else:
            print("No password file found yet. Save a password first!")

    elif command == "3":
        print("Exiting...")
        permission = False
    else:
        print("Invalid option, try again.")
