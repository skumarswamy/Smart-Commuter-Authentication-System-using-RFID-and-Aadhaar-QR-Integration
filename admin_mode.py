from mfrc522 import MFRC522
from firebase_admin import db
import time

reader = MFRC522()

users_ref = db.reference("transitedge/users")


def read_card():

    print("\nTap RFID card...")

    while True:

        (status, _) = reader.MFRC522_Request(reader.PICC_REQIDL)

        if status != reader.MI_OK:
            continue

        (status, uid) = reader.MFRC522_Anticoll()

        if status != reader.MI_OK:
            continue

        card_uid = str(int.from_bytes(uid, byteorder="big"))

        print("Card UID:", card_uid)

        return card_uid


# -------------------------------
# REGISTER USER
# -------------------------------
def register_user(card_uid):

    name = input("Enter Name: ")
    aadhaar = input("Enter Aadhaar UID: ")
    balance = int(input("Enter Initial Balance: "))

    users_ref.child(card_uid).set({
        "name": name,
        "aadhaar_uid": aadhaar,
        "balance": balance,
        "boarding_stop": None
    })

    print("User Registered Successfully")


# -------------------------------
# UPDATE BALANCE
# -------------------------------
def update_balance(card_uid):

    user = users_ref.child(card_uid).get()

    if not user:
        print("User not found")
        return

    print("Current Balance:", user.get("balance", 0))

    amount = int(input("Enter amount to add: "))

    new_balance = user.get("balance", 0) + amount

    users_ref.child(card_uid).update({
        "balance": new_balance
    })

    print("Balance Updated:", new_balance)


# -------------------------------
# VIEW USER
# -------------------------------
def view_user(card_uid):

    user = users_ref.child(card_uid).get()

    if not user:
        print("User not found")
        return

    print("\n--- USER DETAILS ---")
    print("Name:", user.get("name"))
    print("Aadhaar:", user.get("aadhaar_uid"))
    print("Balance:", user.get("balance"))
    print("--------------------")


# -------------------------------
# MAIN ADMIN LOOP
# -------------------------------
def start():

    print("\n===== ADMIN MODE =====")

    while True:

        print("\n1. Register User")
        print("2. Update Balance")
        print("3. View User")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "4":
            break

        card_uid = read_card()

        if choice == "1":
            register_user(card_uid)

        elif choice == "2":
            update_balance(card_uid)

        elif choice == "3":
            view_user(card_uid)

        else:
            print("Invalid choice")

        time.sleep(1)