
# Software Setup

## Development Environment

The project uses the following tools:

- MicroPython on ESP32
- Thonny IDE
- Python 3
- Pandas
- Matplotlib

## ESP32 Sensor Data Logging

1. Connect the ESP32 board to the computer.
2. Open Thonny IDE.
3. Select the MicroPython (ESP32) interpreter.
4. Open `hardware/dht11_logger.py`.
5. Run the program to collect DHT11 readings.

The sensor readings are saved in `readings.csv` on the ESP32.

## Data Analysis on Computer

1. Install the required Python libraries:

```bash
pip install -r requirements.txt
```

2. Run the analysis script from the project directory:

```bash
python software/analyze_sensor_data.py
```

The script displays the sensor readings, calculates average values, and generates temperature and humidity plots.
