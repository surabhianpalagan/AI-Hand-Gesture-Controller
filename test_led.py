import serial
import time

arduino = serial.Serial("COM4", 115200)
time.sleep(2)

arduino.write(b"11111\n")
time.sleep(3)

arduino.write(b"00000\n")

arduino.close()