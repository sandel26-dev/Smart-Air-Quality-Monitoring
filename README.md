
# Smart Air Quality Monitoring and Gas Risk Prediction

An embedded system based on ESP32 and MicroPython, designed to monitor environmental conditions and support gas-risk prediction using machine learning.

## Project Overview

The project aims to develop a smart monitoring system that collects sensor data, analyzes environmental conditions, and eventually uses machine learning techniques to support gas-risk prediction.


## Project Structure

```text
Smart-Air-Quality-Monitoring/
│
├── data/
│   ├── readings.csv
│   └── .gitkeep
│
├── docs/
│   ├── hardware_setup.md
│   ├── software_setup.md
│   ├── temperature_plot.png
│   └── humidity_plot.png
│
├── hardware/
│   └── dht11_logger.py
│
├── software/
│   └── analyze_sensor_data.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Experimental Results

The ESP32 and DHT11 sensor were successfully tested. Temperature and humidity readings were collected and analyzed using Python.

**Collected Data:**
- Number of readings: 14
- Average temperature: 18.0 °C
- Average humidity: 52.0 %

**Temperature vs Time**

![Temperature Plot](docs/temperature_plot.png)

**Humidity vs Time**

![Humidity Plot](docs/humidity_plot.png)

## Documentation

- [Hardware Setup](docs/hardware_setup.md)
- [Software Setup](docs/software_setup.md)


## Hardware Components

- ESP32 development board
- DHT11 temperature and humidity sensor
- MQ-2 gas sensor (planned integration)

## Software and Tools

- MicroPython
- Thonny IDE
- Python
- Pandas
- Matplotlib
- GitHub

## How to Run the Project

### 1. Install Python Dependencies

Open a terminal in the project directory and run:

```bash
pip install -r requirements.txt
```

### 2. Run the Data Analysis Script

Execute the following command:

```bash
python software/analyze_sensor_data.py
```

### 3. View the Results

The script will:
- Load the collected sensor readings from `data/readings.csv`.
- Calculate average temperature and humidity.
- Display the number of recorded measurements.
- Generate temperature and humidity plots.

## Current Implementation

The following tasks have been completed:

- ESP32 board setup and MicroPython configuration.
- DHT11 sensor connection and testing.
- Temperature and humidity data acquisition.
- Automatic data logging every 10 seconds.
- Saving sensor readings in CSV format.
- Data analysis using Python and Pandas.
- Visualization of temperature and humidity readings using Matplotlib.


## Preliminary Machine Learning Experiment

A preliminary machine learning experiment was conducted using the UCI Air Quality dataset.

- Gradient Boosting Regressor was evaluated.
- Test R²: 0.8624
- MAE: 0.33293
- RMSE: 0.48237

Note: This model has not yet been integrated with the ESP32 sensor readings. Further data collection and model adaptation are required.


## Project Files

| File | Description |
|---|---|
| `hardware/dht11_logger.py` | Reads DHT11 data and records it on the ESP32. |
| `data/readings.csv` | Collected temperature and humidity readings. |
| `software/analyze_sensor_data.py` | Analyzes sensor data and generates plots. |

## Future Work

- Integrate the MQ-2 gas sensor safely with the ESP32.
- Collect and analyze gas sensor readings.
- Adapt and integrate a machine learning model using data compatible with the actual ESP32 sensors.
- Integrate the prediction model into the embedded system.
- Develop an alert mechanism for potential gas risks.

## Project Status

**Under Development**

The initial sensor data acquisition and analysis stage has been successfully implemented. Further hardware integration and machine learning development are ongoing.
