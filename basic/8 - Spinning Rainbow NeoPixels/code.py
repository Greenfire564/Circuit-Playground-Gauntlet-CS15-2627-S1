import time
from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.2

rainbow = [
    (255, 0, 0),
    (255, 64, 0),
    (255, 160, 0),
    (128, 255, 0),
    (0, 255, 0),
    (0, 255, 128),
    (0, 255, 255),
    (0, 128, 255),
    (0, 0, 255),
    (128, 0, 255),
]

offset = 0

while True:
    for i in range(10):
        cp.pixels[i] = rainbow[(i + offset) % 10]

    if cp.switch:
        offset = (offset + 1) % 10
    else:
        offset = (offset - 1) % 10

    time.sleep(0.1)