import serial
import time
import smtplib
import mysql.connector
from datetime import datetime

rid = "python1234testmail@gmail.com"
password = "wqby yfxd fzfr espt"
s = smtplib.SMTP('smtp.gmail.com')
s.starttls()
s.login(rid, password)

print("WELCOME TO TEMPERATURE MONITORING SYSTEM WITH EMAIL ALERTS AND DATABASE:")
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="BoozoNattu*81"

)
mycursor = mydb.cursor()

mycursor.execute("CREATE DATABASE IF NOT EXISTS temperature_monitoring")


mycursor.execute("USE temperature_monitoring")

mycursor.execute("""
    CREATE TABLE IF NOT EXISTS temperature_logs (
        id INT AUTO_INCREMENT PRIMARY KEY,
        temperature FLOAT NOT NULL,
        timestamp DATETIME NOT NULL,
        alert_sent BOOLEAN DEFAULT FALSE,
        threshold_value FLOAT
    )
""")


mydb.commit()

setTemp = float(input("Threshold temperature(Celsius) : "))
mail = input("Enter a valid mail ID, where you want the message to be sent: ")
mailSent = 0
readings = 0

ser = serial.Serial(port='COM7', baudrate=9600)

print(f"Connceted to {ser.portstr}")

time.sleep(2)

def log_temperature(temp, threshold, alert_sent):
    query = """INSERT INTO temperature_logs 
               (temperature, timestamp, alert_sent, threshold_value) 
               VALUES (%s, %s, %s, %s)"""

    data = (temp, datetime.now(), alert_sent, threshold)
    mycursor.execute(query, data)
    mydb.commit()


while True:
    if (ser.inWaiting()>0):
        data = ser.readline()
        temp = float(data)
        time.sleep(0.5)
        
        if temp > setTemp:
            readings += 1

            if readings >= 10:
                s.sendmail(rid, mail, msg="Temperature alert!")
                print("Mail Sent")
                readings = 0
                #Upload temp and time to database
                log_temperature(temp, setTemp,True)

        print(temp, " C")


s.quit()