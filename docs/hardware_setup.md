
# Hardware Setup

## ESP32 Development Board

The ESP32 is the main controller of the embedded system. It runs MicroPython and handles sensor data acquisition.

## DHT11 Temperature and Humidity Sensor

The DHT11 sensor is connected to the ESP32 as follows:

| DHT11 Pin | ESP32 Pin |
|---|---|
| VCC | 3V3 |
| DATA | GPIO4 |
| GND | GND |

The sensor provides temperature and humidity readings, which are recorded in a CSV file.

## MQ-2 Gas Sensor

The MQ-2 sensor is planned for future integration.

It has not yet been connected to the ESP32. Proper voltage adaptation and safe wiring must be ensured before integration.
