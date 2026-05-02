import time
import getpass
import datetime

password = "admin"

def log_attempt(user, status):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("log.txt", "a") as f:
        f.write(f"{now} | {user} | {status}\n")

def login():
    success = False

    for i in range(3):
        user = getpass.getpass("Password: ")

        if user == password:
            print("Welcome")
            log_attempt(user, "SUCCESS")
            success = True
            break
        else:
            attempts_left = 3 - i - 1
            print("Wrong password. Attempts left:", attempts_left)
            log_attempt(user, "FAIL")

            if attempts_left == 0:
                print("Access blocked")
            elif attempts_left == 1:
                print("Wait 3 seconds...")
                time.sleep(3)
            else:
                time.sleep(1)

    return success

def show_logs():
    try:
        with open("log.txt", "r") as f:
            print("\n--- LOGS ---")
            print(f.read())
    except:
        print("No logs yet")

def show_stats():
    success = 0
    fail = 0

    try:
        with open("log.txt", "r") as f:
            for line in f:
                if "SUCCESS" in line:
                    success += 1
                elif "FAIL" in line:
                    fail += 1

        print(f"SUCCESS: {success}")
        print(f"FAIL: {fail}")

    except:
        print("No logs yet")

def main():
    while True:
        print("\n1 - Login")
        print("2 - Show logs")
        print("3 - Stats")
        print("4 - Exit")

        choice = input("Choose: ")

        if choice == "1":
            login()
        elif choice == "2":
            show_logs()
        elif choice == "3":
            show_stats()
        elif choice == "4":
            break
        else:
            print("Invalid option")

main()
