import time
from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.2

def to_color(val):
    scaled = int((val + 10) * (255 / 20))
    if scaled < 0:
        return 0
    if scaled > 255:
        return 255
    return scaled


while True:
    x, y, z = cp.acceleration
    r = to_color(x)
    g = to_color(y)
    b = to_color(z)
    cp.pixels.fill((r, g, b))
    time.sleep(0.1)