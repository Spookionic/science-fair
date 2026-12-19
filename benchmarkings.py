# Imports
import time
import hashlib
import hmac
import os
import multiprocessing
# First Tier of Hashing: No hashing
def nohash(Test_Password):
    Start = time.perf_counter()
    Stored = Test_Password
    Is_Valid = (Stored == Test_Password)
    End = time.perf_counter()
    MS = (End - Start) * 1000
    print(f"{MS:.6f} ms")
    time.sleep(0.01)
    return MS
# Second Tier of Hashing: Unsalted SHA-256
def sha256(Test_Password):
    Start = time.perf_counter()
    Stored_Hash = hashlib.sha256(Test_Password.encode("utf-8")).hexdigest()
    Check_Hash = hashlib.sha256(Test_Password.encode("utf-8")).hexdigest()
    Is_Valid = (Stored_Hash == Check_Hash)
    End = time.perf_counter()
    MS_2T = (End - Start) * 1000
    print(f"{MS_2T:.6f} ms")
    time.sleep(0.01)
    return MS_2T
# Third Tier of hashing: Salted PBK whatever it is i aint writing allat
def saltpbk(Test_Password):
    Start = time.perf_counter()
    Salt = os.urandom(64)
    Stored_Hash = hashlib.pbkdf2_hmac("sha256", Test_Password.encode("utf-8"), Salt, 600_000).hex()
    Check_Hash = hashlib.pbkdf2_hmac("sha256", Test_Password.encode("utf-8"), bytes.fromhex(Salt.hex()), 600_000).hex()
    Is_Valid = (Stored_Hash == Check_Hash)
    End = time.perf_counter()
    MS_3T = (End - Start) * 1000
    print(f"{MS_3T:.4f} ms")
    time.sleep(0.01)
    return MS_3T
# Fourth Tier of hashing: full vault stuff
def fullvaultucookedtwin(Test_Password):
    Start = time.perf_counter()
    SSK = os.urandom(64).hex()
    Salt = os.urandom(64)
    CmBInput = (Test_Password + SSK).encode("utf-8")
    Stored_Hash = hashlib.pbkdf2_hmac("sha256", CmBInput, Salt, 600_000).hex()
    Check_Hash = hashlib.pbkdf2_hmac("sha256", CmBInput, bytes.fromhex(Salt.hex()), 600_000).hex()
    IsValid = hmac.compare_digest(Stored_Hash, Check_Hash)
    End = time.perf_counter()
    MS_Tier4 = (End - Start) * 1000
    print(f"{MS_Tier4:.4f} ms")
    time.sleep(0.01)
    return MS_Tier4
# Benchmark FINAL BOSS
def BMFINALBOSS(durationinsec):
    sampled_data = "123"
    count = 0
    deadline = time.perf_counter() + durationinsec
    while time.perf_counter() < deadline:
        fullvaultucookedtwin(sampled_data)
        count += 1
    return count
if __name__ == "__main__":
    print("Running CPU core tests...")
    cores = os.cpu_count()
    duration = 5
    with multiprocessing.Pool(processes=cores) as pool:
        results = pool.map(BMFINALBOSS, [duration] * cores)
    TtL_Hashes = sum(results)
    HPS = TtL_Hashes / duration
    print("These are the current stats:")
    time.sleep(0.5)
    print(f"Total Cores used: {cores}")
    time.sleep(0.5)
    print(f"Total Hashes in {duration}s: {TtL_Hashes}")
    time.sleep(0.5)
    print(f"Multi Core throughput: {HPS:.2f} hashes/sec")
    Testing_Password = input("\nPlease enter a password to test: ")

    nhmean_sum = 0
    shamean_sum = 0
    saltmean_sum = 0
    fullvaultmean_sum = 0
    for i in range(10):
        nhmean_sum += nohash(Testing_Password)
        shamean_sum += sha256(Testing_Password)
        saltmean_sum += saltpbk(Testing_Password)
        fullvaultmean_sum += fullvaultucookedtwin(Testing_Password)
    print("\nCalculating mean of all tests...")
    nhmean = nhmean_sum / 10
    shamean = shamean_sum / 10
    saltmean = saltmean_sum / 10
    fullvaultmean = fullvaultmean_sum / 10
    time.sleep(3)
    print(f"No hashing mean: {nhmean:.6f} milliseconds")
    time.sleep(0.5)
    print(f"Sha256 hashing mean: {shamean:.6f} milliseconds")
    time.sleep(0.5)
    print(f"Salt hashing mean: {saltmean:.6f} milliseconds")
    time.sleep(0.5)
    print(f"Salting + Peppering mean: {fullvaultmean:.6f} milliseconds.")
    time.sleep(0.5)
    print("Tests are done!")








