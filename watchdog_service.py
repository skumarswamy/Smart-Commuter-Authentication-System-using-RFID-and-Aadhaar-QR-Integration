import time

def start():
    print("Watchdog started")

    while True:
        try:
            with open("/dev/watchdog", "w") as f:
                f.write("\n")
        except:
            pass

        time.sleep(5)