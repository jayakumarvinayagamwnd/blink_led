# Blink LED - Raspberry Pi Pico Project

MicroPython project for Raspberry Pi Pico with an OLED display (SSD1306) and I2C functionality.

## Files

| File | Description |
|------|-------------|
| `oled_timer.py` | Main timer application that displays elapsed time on an OLED display and blinks an LED every minute |
| `I2C_Scanner.py` | Scans the I2C bus for connected devices and prints their addresses |
| `ssd1306.py` | MicroPython driver for the SSD1306 OLED display (128×64 pixels) |

## Hardware Setup

### I2C Connections (I2C0)
| Pin | Function |
|-----|----------|
| GP0 | SDA |
| GP1 | SCL |

### OLED Display (SSD1306)
- Connected via I2C0 (GP0 SDA, GP1 SCL)
- Resolution: 128×64 pixels

### LED
- An external LED with an appropriate resistor should be connected (pin configuration defined in `timer_blink` module)

## How It Works

### I2C Scanner (`I2C_Scanner.py`)
- Initialises I2C0 on pins GP0 (SDA) and GP1 (SCL) at 400 kHz
- Performs a scan of the I2C bus
- Prints the addresses of all detected devices, or a "No I2C devices found" message

### OLED Timer (`oled_timer.py`)
- Initialises the I2C bus and OLED display
- Tracks elapsed time from script start using `time.ticks_ms()`
- Displays a live-updating timer in `HH:MM:SS` format on the OLED
- Blinks the LED once every minute via the `timer_blink` module
- Updates the display every 200 ms

## Uploading to Raspberry Pi Pico

Use the `mpremote` tool to copy files to the Pico over USB (connected via `COM17`).

> **Note:** Change `COM17` to match your Pico's serial port (e.g. `COM3`, `COM5`, etc.).

### Upload SSD1306 Driver
```cmd
py -m mpremote connect COM17 cp ssd1306.py :ssd1306.py
```
Copies the SSD1306 OLED display driver to the Pico.

### Upload I2C Scanner
```cmd
py -m mpremote connect COM17 cp I2C_Scanner.py :I2C_Scanner.py
```
Copies the I2C scanner utility to the Pico. Run it later to verify connected I2C devices.

### Upload OLED Timer as main.py
```cmd
py -m mpremote connect COM17 cp oled_timer.py :main.py
```
Copies the timer application as `main.py` on the Pico. This makes it run automatically on boot (Raspberry Pi Pico executes `main.py` on start-up).

## Running

1. After uploading, the Pico will auto-start the timer if `oled_timer.py` was uploaded as `main.py`
2. To run the I2C scanner manually, connect to the Pico REPL and execute:
   ```python
   exec(open('I2C_Scanner.py').read())
   ```
   or use `mpremote`:
   ```cmd
   py -m mpremote connect COM17 run I2C_Scanner.py
   ```

## Dependencies

- MicroPython firmware on Raspberry Pi Pico
- SSD1306 OLED display connected via I2C
- External LED with resistor (for blink functionality)
- `timer_blink` module (ensure it is also uploaded to the Pico)