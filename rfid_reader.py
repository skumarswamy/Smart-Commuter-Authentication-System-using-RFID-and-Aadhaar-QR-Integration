from mfrc522 import MFRC522
import time
from event_queue import event_queue
from ticket_logic import process_tap
from system_state import update_count, get_density
from firebase_logger import log_crowd
from gps_simulator import current_stop

reader = MFRC522()

def start():

    print("RFID started")

    while True:

        (status, _) = reader.MFRC522_Request(reader.PICC_REQIDL)

        if status != reader.MI_OK:
            continue

        (status, uid) = reader.MFRC522_Anticoll()

        if status != reader.MI_OK:
            continue

        card_uid = str(int.from_bytes(uid, "big"))

        if not current_stop:
            event_queue.put(("No GPS", "Wait"))
            continue

        line1, line2 = process_tap(card_uid, current_stop)

        action = "IN" if "IN" in line1 else "OUT"

        count = update_count(action)
        density = get_density()

        event_queue.put((line1, f"P:{count} {density}"))

        log_crowd(count, density)

        time.sleep(2)