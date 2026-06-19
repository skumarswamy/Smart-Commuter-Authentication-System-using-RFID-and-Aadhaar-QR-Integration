import threading
import RPi.GPIO as GPIO

from lcd_display import display_worker
from rfid_reader import start as rfid_start
from aadhaar_listener import start as aadhaar_start
from gps_simulator import start as gps_start
from watchdog_service import start as watchdog_start
from barcode_scanner import start as barcode_start

import firebase_init

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

print("TransitEdge System Starting")

threads = [
    threading.Thread(target=display_worker, daemon=True),
    threading.Thread(target=rfid_start),
    threading.Thread(target=barcode_start),   
    threading.Thread(target=gps_start),
    threading.Thread(target=watchdog_start, daemon=True)
]

for t in threads:
    t.start()

for t in threads:
    t.join()