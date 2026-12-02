# Imports
import hashlib
import json
import os
import time
# Variables :0
ACCOUNT_DATA = {}
BASE_DIRECTORY = os.path.dirname(os.path.abspath(__file__))
ACCOUNTS_FILE = os.path.join(BASE_DIRECTORY, "accounts.json")
Login_Tries = 0
# Account Saving Part
if os.path.exists(ACCOUNTS_FILE):
    print("Accountdata.json found!")
    with open(ACCOUNTS_FILE, "r") as f:
        ACCOUNT_DATA.update(json.load(f))
else:
    print("WE HAVE NOT FOUND THE ACCOUNT DATA")
def account_save():
    with open(ACCOUNTS_FILE, "w") as f:
        json.dump(ACCOUNT_DATA, f)
def clear_console():
    os.system("cls" if os.name == "nt" else "clear")
# Actual Code
Main_Loop = True
Signin_Loop = True
logged_in = False
if logged_in == False:
    while Main_Loop is True:
        Main_Choice = input("Welcome user! If you already have a account please type 'sign in', \nif you don't, instead type 'sign up'! ").strip().lower()
        if Main_Choice == "signup":
            Signup_Username_Choice = input("Please enter a username. ")
            Username = hashlib.sha256(Signup_Username_Choice.encode()).hexdigest()
            time.sleep(1)
            Signup_Password_Choice = input("\nPlease enter a password. ")
            Password = hashlib.sha256(Signup_Password_Choice.encode()).hexdigest()
            ACCOUNT_DATA[Username] = [Password]
            account_save()
            time.sleep(2)
            clear_console()
        elif Main_Choice == "signin":
            while Signin_Loop is True:
                if Login_Tries == 5:
                    print("You have failed to login five times. You are now unable to login for one minute.")
                    time.sleep(60)
                if Login_Tries == 10:
                    print("You have failed to login ten times. You are now unable to login for five minutes.")
                    time.sleep(300)
                Signin_Username_Input = input("Please enter your username. ")
                time.sleep(1)
                Username_Login_Choice = hashlib.sha256(Signin_Username_Input.encode()).hexdigest()
                if Username_Login_Choice in ACCOUNT_DATA:
                    Signin_Password_Input = input("Please enter your password. ")
                    Password_Login_Choice = hashlib.sha256(Signin_Password_Input.encode()).hexdigest()
                    if Password_Login_Choice in ACCOUNT_DATA[Username_Login_Choice]:
                        print("Thank you for logging in!")
                        logged_in = True
                    else:
                        print("Incorrect password, please try again.")
                        Login_Tries += 1
                else:
                    print("Incorrect username, please try again.")
                    Login_Tries += 1
                    
        
