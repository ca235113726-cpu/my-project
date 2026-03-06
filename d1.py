import serial
import datetime
import time
arduino = serial.Serial('COM9', 9600, timeout=.1)
time.sleep(4)
var='0'
c = var.encode()
print(c)
arduino.write(c)
# ard.write(c)
time.sleep(4)