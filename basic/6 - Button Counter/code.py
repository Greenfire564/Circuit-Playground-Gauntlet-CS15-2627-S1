import time
from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.2
count = 0

while True:
    if cp.button_a:
        count += 1
        print("Count:", count)
        time.sleep(0.25)

    if cp.button_b:
        count -= 1
        print("Count:", count)
        time.sleep(0.25)

    value = abs(count)
    hundreds = (value // 100) % 10
    tens = (value // 10) % 10
    ones = value % 10

    cp.pixels.fill((0, 0, 0))

    for i in range(hundreds):
        cp.pixels[i] = (255, 0, 0)

    for i in range(tens):
        cp.pixels[3 + i] = (0, 255, 0)

    for i in range(ones):
        cp.pixels[6 + i] = (0, 0, 255)

    time.sleep(0.05)