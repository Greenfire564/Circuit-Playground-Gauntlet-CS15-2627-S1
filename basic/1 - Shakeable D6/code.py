import random
import time
from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.2

while True:
    if cp.shake():
        roll = random.randint(1, 6)
        print("Rolled:", roll)

        cp.pixels.fill((0, 0, 0))

        for i in range(roll):
            cp.pixels[i] = (0, 255, 0)

        time.sleep(0.5)