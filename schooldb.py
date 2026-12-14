# Imports
import random
import json
import os
import time
# Variables
Logged_In = False
Login_Tries = 0
pictures = ["Water", "Mona Lisa", "Cat", 
            "Door", "H2O", "Dirt Block",
            "Chicken", "French Fry", "Cheese"]
ACCOUNT_DATA = {}
PASSWORDS = {}
BASE_DIRECTORY = os.path.dirname(os.path.abspath(__file__))
ACCOUNTS_FILE = os.path.join(BASE_DIRECTORY, "schoolaccounts.json")
global PicturePick1
global PicturePick2
# Account Saving Part + Password Saving
if os.path.exists(ACCOUNTS_FILE) != False:
    if os.path.exists(ACCOUNTS_FILE):
        with open(ACCOUNTS_FILE, "r") as f:
            ACCOUNT_DATA.update(json.load(f))
# Functions
def account_activate():
    with open(ACCOUNTS_FILE, "w") as f:
        json.dump(ACCOUNT_DATA, f)
def clear_console():
    os.system("cls" if os.name == "nt" else "clear")  
# Main Code:
Choice = input("Welcome user! Would you like to sign in, or activate your account? \n'activate account' and 'sign in' are your options! ").lower().replace(" ", "")

if Choice == 'activateaccount':
    clear_console()
    ActivateAccountChoice = input("Please enter your student ID, a dash, followed by your date of birth. (example: 202604452-03092010) ")
    while True:
        if Logged_In == True:
            break
        if ActivateAccountChoice in ACCOUNT_DATA:
            while True:
                if Logged_In == True:
                    break
                ActivateAccountPasswordChoice = input("\nPlease enter a 12+ digit alphanumeric password to be your password. \n(example: spidermant0byfoxchickennuggets)")
                if len(ActivateAccountPasswordChoice) >= 12 and \
                ActivateAccountPasswordChoice.isalnum() and \
                ActivateAccountPasswordChoice != "spidermant0byfoxchickennuggets":
                    random.shuffle(pictures)
                    print("1:", pictures[0], " 2:", pictures[1], " 3:", pictures[2])
                    print("4:", pictures[3], " 5:", pictures[4], " 6:", pictures[5])
                    print("7:", pictures[6], " 8:", pictures[7], " 9:", pictures[8])
                    while True:
                        PicturePick1 = int(input("\nLast step, now pick one image to be your 2-Factor-Authentication! \n(pick a picture, 1-9) "))
                        PicturePick2 = int(input("One more picture! \n(also pick a picture 1-9) "))
                        if 1 <= PicturePick1 <= 9 and 1 <= PicturePick2 <= 9 and PicturePick1 != PicturePick2:
                            print("Congrats! Your account has now been activated, the console shall now reset so you can sign in!")
                            ActivatedAccount, ActivatedAccountBirthday = ActivateAccountChoice.split("-")
                            del ACCOUNT_DATA[ActivateAccountChoice]
                            ACCOUNT_DATA[ActivatedAccount] = {
                                "password": ActivateAccountPasswordChoice,
                                "pictures": [pictures[PicturePick1 - 1], pictures[PicturePick2 - 1]],
                                "birthdate": ActivatedAccountBirthday
                            }
                            account_activate()
                            time.sleep(2)
                            clear_console()
                            Logged_In = True 
                            break
                        else:
                            print("Sorry bud, but that's not one of the pictures I gave you. Pick again!")
                else:
                    print("Your password didn't meet our requirements. Try again!")

        else:
            print("Thats not a account bud.")
            break
elif Choice == "signin":
    while True:
        if Login_Tries >= 10:
            print("Too many login tries, you can't login for 15 minutes.")
            time.sleep(600+300)
        SignInUsername = input("Please enter your username.")
        if SignInUsername in ACCOUNT_DATA:
            time.sleep(1)
            SignInPassword = input("Please enter your password.")
            if SignInPassword == ACCOUNT_DATA[SignInUsername]["password"]:
                random.shuffle(pictures)
                time.sleep(1)
                print("1:", pictures[0], " 2:", pictures[1], " 3:", pictures[2])
                print("4:", pictures[3], " 5:", pictures[4], " 6:", pictures[5])
                print("7:", pictures[6], " 8:", pictures[7], " 9:", pictures[8])
                while True:
                    if Login_Tries >= 10:
                        print("Too many login tries, you can't login for 15 minutes.")
                        time.sleep(600+300)
                    SignInPicture1 = int(input("Please pick your first picture."))
                    time.sleep(1)
                    SignInPicture2 = int(input("Please pick your second picture."))
                    AccountPictureChoice = ACCOUNT_DATA[SignInUsername]["pictures"]
                    if (SignInPicture1 in AccountPictureChoice) and \
                    (SignInPicture2 in AccountPictureChoice) and \
                    (SignInPicture1 != SignInPicture2):
                        print("Thanks for logging in, and going through this sign-in and up page! \nI spent two-ish days coding this to replicate my school's sign in page, so I'm glad you used it! Byee!")
                    else:
                        print("Oops! Wrong pictures!")
                        Login_Tries = Login_Tries + 1
            else:
                print("Sorry bud, but that's not the password you set.")
                Login_Tries = Login_Tries + 1
                time.sleep(2)
        else:
            print("That's not a username.")
            time.sleep(2)
            
