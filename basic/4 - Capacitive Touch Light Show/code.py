import time
from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.2

pads = [cp.touch_A1, cp.touch_A2, cp.touch_A3, cp.touch_A4, cp.touch_A5, cp.touch_A6, cp.touch_A7, cp.touch_TX]
colors = [
    (255, 0, 0),
    (255, 127, 0),
    (255, 255, 0),
    (0, 255, 0),
    (0, 255, 255),
    (0, 0, 255),
    (128, 0, 255),
    (255, 0, 128),
]
states = [False] * 8

while True:
    for i in range(8):
        if pads[i]:
            states[i] = not states[i]
            if states[i]:
                cp.pixels[i] = colors[i]
            else:
                cp.pixels[i] = (0, 0, 0)
            time.sleep(0.25)
    time.sleep(0.05)