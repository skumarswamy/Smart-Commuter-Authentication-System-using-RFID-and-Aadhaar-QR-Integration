from firebase_admin import db
from datetime import datetime

FARE_PER_STOP = 5

def process_tap(card_uid, current_stop):

    users_ref = db.reference("transitedge/users")
    trips_ref = db.reference("transitedge/trips")

    user = users_ref.child(card_uid).get()

    if not user:
        return "Unknown", ""

    name = user["name"]
    balance = user.get("balance", 100)
    boarding = user.get("boarding_stop")

    # TAP IN
    if not boarding:
        users_ref.child(card_uid).update({
            "boarding_stop": current_stop
        })
        return f"IN {name}", current_stop["name"]

    # TAP OUT
    stops = abs(current_stop["id"] - boarding["id"])
    fare = max(5, stops * FARE_PER_STOP)

    new_balance = balance - fare

    if new_balance < 0:
        return "Low Balance", ""

    users_ref.child(card_uid).update({
        "balance": new_balance,
        "boarding_stop": None
    })

    trips_ref.push({
        "uid": card_uid,
        "from": boarding["name"],
        "to": current_stop["name"],
        "fare": fare,
        "time": datetime.now().isoformat()
    })

    return f"Fare ₹{fare}", f"Bal {new_balance}"