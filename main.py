from mfrc522 import MFRC522
import time

rdr = MFRC522()

print("RFID Ready...")

while True:
    stat, tag_type = rdr.request(rdr.REQIDL)

    if stat == rdr.OK:
        stat, uid = rdr.anticoll()

        if stat == rdr.OK:
            print("Card UID:", uid)

    time.sleep(1)