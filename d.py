import serial
import datetime
import time
arduino = serial.Serial('COM9', 9600, timeout=.5)
time.sleep(4)
var='1'
c = var.encode()
print(c)
arduino.write(c)
# ard.write(c)
time.sleep(4)