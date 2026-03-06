import os
import glob
import serial  # import serial pacakge
import sys  # import system package
import urllib3
import urllib.request
from time import sleep
import mysql.connector
arduino = serial.Serial('COM9', 9600, timeout=.1)
count = 0

while True:
    data = arduino.readline()[:-2]  # the last
    # bit gets rid of the new-line chars


    if data:
        data = data.decode('utf-8')
        data_v = str(data)
        print(data_v)
        data_v = data_v.split(' ')
        temp = data_v[1]
        hum = data_v[2]
        soil = data_v[3]
        r = data_v[4]
        l = data_v[4]
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1iotw')
        cursor = conn.cursor()
        cursor.execute("update iot set t='"+str(temp)+"',h='"+str(hum)+"',s='"+str(soil)+"',r='"+str(r)+"',l='"+str(l)+"' where id='1'")
        conn.commit()
        conn.close()





