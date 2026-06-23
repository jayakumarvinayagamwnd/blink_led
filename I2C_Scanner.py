from machine import Pin, I2C

# I2C0 on GP0 (SDA) and GP1 (SCL)
i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)

print("Scanning I2C bus...")

devices = i2c.scan()

if devices:
    print("Devices found:")
    for device in devices:
        print("Address:", hex(device))
else:
    print("No I2C devices found")