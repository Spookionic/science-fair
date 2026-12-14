# Imports
import hashlib
import json
import os
import time
import base64
import hmac
import struct
# Variables :0
ACCOUNT_DATA = {}
PASSWORDS = {}
BASE_DIRECTORY = os.path.dirname(os.path.abspath(__file__))
ACCOUNTS_FILE = os.path.join(BASE_DIRECTORY, "a.json")
PASSWORDS_FILE = os.path.join(BASE_DIRECTORY, "p.json")
Login_Tries = 0
SecretKey = "37abb662fd25cded1f2e469b368c563b30b3363b75429cbbf83efd638dfadf2a42ca87588368fee9499b0efade761d0402ce336483f000813f95e652600fda4c"
# Account Saving Part + Password Saving
if os.path.exists(PASSWORDS_FILE) != False or os.path.exists(ACCOUNTS_FILE) != False:
    if os.path.exists(ACCOUNTS_FILE):
        with open(ACCOUNTS_FILE, "r") as f:
            ACCOUNT_DATA.update(json.load(f))
    if os.path.exists(PASSWORDS_FILE):
        with open(PASSWORDS_FILE, "r") as f:
            PASSWORDS.update(json.load(f))
# Functions
def password_save():
    with open(PASSWORDS_FILE, "w") as f:
        json.dump(PASSWORDS, f)
def account_save():
    with open(ACCOUNTS_FILE, "w") as f:
        json.dump(ACCOUNT_DATA, f)
def clear_console():
    os.system("cls" if os.name == "nt" else "clear")   
def generate_totp(totp_secret):
    totp_key = base64.b32decode(totp_secret.replace(" ", "").upper())
    counter = int(time.time()) // 30
    counter_bytes = struct.pack(">Q", counter)
    digest = hmac.new(totp_key, counter_bytes, hashlib.sha1).digest()
    offset = digest[-1] & 0x0F
    binary_code = struct.unpack(">I", digest[offset:offset + 4])[0] & 0x7FFFFFFF
    return f"{binary_code % 1000000:06d}"

# Actual Code
Main_Loop = True
Signin_Loop = True
logged_in = False
while logged_in is False:
    if logged_in is True:
       break
    while Main_Loop is True:
        if logged_in is True:
           break
        if os.path.exists(PASSWORDS_FILE) != True or os.path.exists(ACCOUNTS_FILE) != True:
           print("I'm sorry, but it appears one of the key files required to run this program is missing. \nIf you have not edited any files, please change your passwords as they may be compromised.")
           exit()
        Main_Choice = input("Welcome user! If you already have a account please type 'sign in', \nif you don't, instead type 'sign up'! ").lower().replace(" ", "")
        if Main_Choice == "signup":
           Salt = os.urandom(64).hex()
           Signup_Username_Choice = input("\nPlease enter a username. ")
           time.sleep(1)
           Signup_Password_Choice = input("Please enter a password. ")
           Username = hashlib.sha256(Signup_Username_Choice.encode()).hexdigest()
           Hashed_Password = hashlib.pbkdf2_hmac("sha256", 
                                                 (Signup_Password_Choice + SecretKey).encode("utf-8"), 
                                                 Salt, 
                                                 600000).hex()
           Password = Salt.hex() + ":" + Hashed_Password
           ACCOUNT_DATA[Username] = {
               "salt": Salt,
               "hashed_password": Hashed_Password
           }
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
                Signin_Username_Input = input("\nPlease enter your username. ")
                time.sleep(1)
                global Username_Login_Choice
                Username_Login_Choice = hashlib.sha256(Signin_Username_Input.encode()).hexdigest()
                if Username_Login_Choice in ACCOUNT_DATA:
                    Signin_Password_Input = input("Please enter your password. ")
                    Salt_Hex = ACCOUNT_DATA[Username]["salt"]
                    Hash_Hex = ACCOUNT_DATA[Username]["hashed_password"]
                    Check_Hash = hashlib.pbkdf2_hmac(
                        "sha256",
                        (Signin_Password_Input + SecretKey).encode("utf-8"),
                        bytes.fromhex(Salt_Hex),
                        600000
                    )
                    if hmac.compare_digest(Check_Hash, Hash_Hex):
                       print("Thank you for logging in!")
                       clear_console()
                       logged_in = True
                       break
                    else:
                       print("Incorrect password, please try again.")
                       Login_Tries += 1
                else:
                   print("Incorrect username, please try again.")
                   Login_Tries += 1
        else:
           print("Oops! Thats not one of the options I gave you.")
           time.sleep(3)
if logged_in == True:
   while logged_in is True:
        Logged_In_User = Username_Login_Choice
        if Logged_In_User not in PASSWORDS:
            PASSWORDS[Logged_In_User] = {}
            password_save()
        Logged_In_Choice = input(f"Welcome user! \nIf you would like to see current passwords, edit passwords, or add a new password \nplease type 'see passwords' and 'add password'! ").lower().replace(" ", "")
        if Logged_In_Choice == "seepasswords":
            while True:
                    Password_Names = ", ".join(PASSWORDS[Logged_In_User].keys())
                    Password_View_Choice = input(f"\nYour current passwords are: {Password_Names}. \nIf you would like to view any of them, please type that password's name. \nIf not, just type 'back'. ").replace(" ", "")
                    if Password_View_Choice in PASSWORDS[Logged_In_User]:
                        Entry_Requested = PASSWORDS[Logged_In_User][Password_View_Choice]
                        if "totp_secret" in Entry_Requested and Entry_Requested["totp_secret"] != "":
                            print(f"\nPassword: {Entry_Requested['password']}")
                            print(f"Date created: {Entry_Requested['date_created']}")
                            for i in range(60):
                                TOTP_Code = generate_totp(Entry_Requested["totp_secret"])
                                Seconds_Left = 30 - (int(time.time()) % 30)
                                print(f"Code: {TOTP_Code} (expires in {Seconds_Left:02d}s)   ", end="\r", flush=True)
                                time.sleep(1)
                            print()
                            Password_View_Choice = input("'back' to go to the main menu, the code has stopped generating. \nIf you would like to see it again, please go through the same route. ")
                            break
                        else:
                            Password_Viewing_Choice = input(f"""Password: {Entry_Requested['password']}
                                                                Date Created: {Entry_Requested['date_created']}
                                                                'back' to go back to the main menu.""")
                    elif Password_View_Choice == "back":
                        break
                    else:
                        print("That's not a password or a option I gave you dude.")    
                        break          
        elif Logged_In_Choice == "addpassword":
            New_Password_Name = input("\nPlease enter a name for this password. ")
            time.sleep(1)
            New_Password_Password = input("Please enter the password for this password. ")
            PASSWORDS[Logged_In_User][New_Password_Name] = {
                "password": New_Password_Password,
                "date_created": time.strftime("%Y-%m-%d"),
            }
            print("This password has currently been saved!")
            password_save()
            time.sleep(1)
            clear_console()
        elif Logged_In_Choice == "editpassword":
            Edit_Password_Choice = input(f"{list(PASSWORDS[Logged_In_User].keys())} out of those passwords, please select one to edit. ")
            if Edit_Password_Choice in PASSWORDS[Logged_In_User]:
                TOTP_Link = input("\nPlease enter the code generated by your app to link. ")
                PASSWORDS[Logged_In_User][Edit_Password_Choice]["totp_secret"] = TOTP_Link
                password_save()
                print("T.O.T.P has been added!")
                clear_console()
            else:
                print("That just isn't a password dude.")
        