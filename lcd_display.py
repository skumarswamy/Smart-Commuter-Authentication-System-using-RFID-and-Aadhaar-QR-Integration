from RPLCD.gpio import CharLCD
import time
from event_queue import event_queue

lcd = CharLCD(
    numbering_mode="BCM",
    pin_rs=5,
    pin_e=6,
    pins_data=[12,13,16,20],
    cols=16,
    rows=2
)

def display_worker():
    print("LCD thread started")

    while True:
        event = event_queue.get()

        line1 = event[0]
        line2 = event[1] if len(event) > 1 else ""

        try:
            lcd.clear()
            time.sleep(0.1)

            lcd.write_string(line1[:16])
            lcd.cursor_pos = (1,0)
            time.sleep(0.05)

            lcd.write_string(line2[:16])

        except Exception as e:
            print("LCD error:", e)

        event_queue.task_done()