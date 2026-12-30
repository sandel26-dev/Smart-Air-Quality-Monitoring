
import pandas as pd

# Read the sensor database
from pathlib import Path

data_file = Path(__file__).resolve().parent.parent / "data" / "readings.csv"
data = pd.read_csv(data_file)

# Display the data
print("Sensor Data:")
print(data)

# Calculate statistics
print("\nAverage Temperature:")
print(data["Temperature_C"].mean())

print("\nAverage Humidity:")
print(data["Humidity_%"].mean())

print("\nNumber of readings:")
print(len(data))

import matplotlib.pyplot as plt

# Plot temperature
plt.figure(figsize=(8, 4))
plt.plot(data["Time_s"], data["Temperature_C"], marker="o")
plt.title("Temperature vs Time")
plt.xlabel("Time (seconds)")
plt.ylabel("Temperature (C)")
plt.grid()
plt.show()

# Plot humidity
plt.figure(figsize=(8, 4))
plt.plot(data["Time_s"], data["Humidity_%"], marker="o")
plt.title("Humidity vs Time")
plt.xlabel("Time (seconds)")
plt.ylabel("Humidity (%)")
plt.grid()
plt.show()
