from machine import Pin, I2C
from ssd1306 import SSD1306_I2C
import time
import timer_blink

# OLED setup
i2c = I2C(0, sda=Pin(0), scl=Pin(1))
oled = SSD1306_I2C(128, 64, i2c)

start_time = time.ticks_ms()
last_blink_minute = -1

while True:
    elapsed = time.ticks_diff(time.ticks_ms(), start_time)

    hours = elapsed // 3600000
    minutes = (elapsed % 3600000) // 60000
    seconds = (elapsed % 60000) // 1000

    timer_str = "{:02d}:{:02d}:{:02d}".format(
        hours, minutes, seconds
    )

    # Blink LED once every minute
    if minutes != last_blink_minute:
        timer_blink.blink()
        last_blink_minute = minutes

    oled.fill(0)
    oled.text("TIMER", 35, 10)
    oled.text(timer_str, 30, 40)
    oled.show()

    time.sleep_ms(200)