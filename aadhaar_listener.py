import socket
from event_queue import event_queue

def start():
    s = socket.socket()
    s.bind(("0.0.0.0", 5000))
    s.listen(1)

    print("Aadhaar listener started")

    while True:
        conn, _ = s.accept()
        data = conn.recv(1024).decode()

        if len(data) > 5:
            event_queue.put(("Verified", data))
        else:
            event_queue.put(("Not Verified", ""))

        conn.close()