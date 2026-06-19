import sys
from event_queue import event_queue
import xml.etree.ElementTree as ET

def parse_aadhaar(xml_data):

    try:
        root = ET.fromstring(xml_data)

        uid = root.attrib.get("uid")
        name = root.attrib.get("name")

        return uid, name

    except:
        return None, None


def start():

    print("Barcode Scanner Ready (Scan QR)")

    while True:

        try:
            data = input().strip()

            if not data:
                continue

            print("Scanned Data:", data)

            # Aadhaar QR → XML
            if data.startswith("<?xml"):

                uid, name = parse_aadhaar(data)

                if uid:
                    print("Aadhaar Verified:", name)

                    event_queue.put(("Verified", name))
                else:
                    event_queue.put(("Invalid QR", ""))

            else:
                event_queue.put(("Unknown QR", ""))

        except Exception as e:
            print("Scanner error:", e)