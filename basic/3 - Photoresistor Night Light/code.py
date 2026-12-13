import time
from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.2

while True:
    print("Light:", cp.light)
    if cp.light < 50:
        cp.pixels.fill((255, 200, 100))
    else:
        cp.pixels.fill((0, 0, 0))
    time.sleep(0.2)