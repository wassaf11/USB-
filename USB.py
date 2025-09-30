import serial
import time

ser = serial.Serial('/dev/ttyACM0',115200,timeout =1)
time.sleep(0.5)
ser.write(b'hello USB\n')
print("You sent: Hi USB")

response = ser.readline().decode(errors='ignore').strip()

if response :
    print("Received:", response)
else :
    print('No response from stm32')


ser.close()