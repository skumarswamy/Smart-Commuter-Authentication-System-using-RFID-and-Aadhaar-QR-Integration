import time
import random
from geofence import detect_stop
from event_queue import event_queue

BASE_LAT = 12.6385321
BASE_LON = 77.4404242

current_stop = None

def start():
    global current_stop

    print("GPS Simulator started")

    while True:
        lat = BASE_LAT + random.uniform(-0.00005, 0.00005)
        lon = BASE_LON + random.uniform(-0.00005, 0.00005)

        stop = detect_stop(lat, lon)

        stop_name = stop["name"] if stop else "Unknown Stop"

        print(f"GPS: {lat:.6f}, {lon:.6f} → {stop_name}")

        current_stop = stop

        event_queue.put(("Stop", stop_name))

        time.sleep(2)