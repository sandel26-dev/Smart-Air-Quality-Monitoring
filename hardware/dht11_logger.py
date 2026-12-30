import dht
from machine import Pin
import time

sensor = dht.DHT11(Pin(4))

filename = "readings.csv"

# Create the CSV file if it does not exist
try:
    with open(filename, "r") as file:
        pass
except OSError:
    with open(filename, "w") as file:
        file.write("Time_s,Temperature_C,Humidity_%\n")

start_time = time.ticks_ms()

while True:
    sensor.measure()

    temperature = sensor.temperature()
    humidity = sensor.humidity()

    elapsed = time.ticks_diff(
        time.ticks_ms(), start_time
    ) // 1000

    with open(filename, "a") as file:
        file.write(
            "{},{},{}\n".format(
                elapsed, temperature, humidity
            )
        )

    print("Time:", elapsed, "s")
    print("Temperature:", temperature, "C")
    print("Humidity:", humidity, "%")
    print("-------------------")

    time.sleep(10)
