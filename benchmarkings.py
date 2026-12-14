# Imports
import time
import hashlib
import hmac
import os
# Actual code (im about to have a bad time)
Testing_Password = input("Please enter a password to test: ")
time.sleep(1)
Hash2Test = input("Please select a hashing method to test. \n'nohash' and 'sha256' are your options.")
# First Tier of Hashing: No hashing
def nohash(Test_Password):
    Start = time.perf_counter()
    Stored = Test_Password
    Is_Valid = (Stored == Test_Password)
    End = time.perf_counter()
    MS = (End - Start) * 1000
    print(f"Plain text took: {MS:.6f} ms")
# Second Tier of Hashing: Unsalted SHA-256
def sha256(Test_Password):
    Start = time.perf_counter()
    Stored_Hash = hashlib.sha256(Test_Password.encode("utf-8")).hexdigest()
    Check_Hash = hashlib.sha256(Test_Password.encode("utf-8")).hexdigest()
    Is_Valid = (Stored_Hash == Check_Hash)
    End = time.perf_counter()
    MS_2T = (End - Start) * 1000
    print(f"Tier 2 (SHA-256) took: {MS_2T:.6f} miliseconds.")
# Third Tier of hashing: Salted PBK whatever it is i aint writing allat
def saltpbk(Test_Password):
    Start = time.perf_counter()
    Salt = os.urandom(64)
    Stored_Hash = hashlib.pbkdf2_hmac("sha256", Test_Password.encode("utf-8"), Salt, 600_000).hex()
    Check_Hash = hashlib.pbkdf2_hmac("sha256", Test_Password.encode("utf-8"), bytes.fromhex(Salt.hex()), 600_000).hex()
    Is_Valid = (Stored_Hash == Check_Hash)
    End = time.perf_counter()
    MS_3T = (End - Start) * 1000
    print(f"Tier 3 (Salt) took: {MS_3T:.4f} miliseconds")
if Hash2Test == "nohash":
    nohash(Testing_Password)
elif Hash2Test == "sha256":
    sha256(Testing_Password)
elif Hash2Test == "saltpbk":
    saltpbk(Testing_Password)


