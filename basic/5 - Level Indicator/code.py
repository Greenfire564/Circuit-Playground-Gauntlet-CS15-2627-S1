import time
from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.2

while True:
    x, y, z = cp.acceleration
    cp.pixels.fill((0, 0, 0))

    if x < -1:
        cp.pixels[7] = (255, 0, 0)
        cp.pixels[8] = (255, 0, 0)
        cp.play_tone(300, 0.1)
    elif x > 1:
        cp.pixels[2] = (0, 0, 255)
        cp.pixels[3] = (0, 0, 255)
        cp.play_tone(500, 0.1)

    if y < -1:
        cp.pixels[0] = (0, 255, 0)
        cp.pixels[9] = (0, 255, 0)
        cp.play_tone(400, 0.1)
    elif y > 1:
        cp.pixels[4] = (255, 255, 0)
        cp.pixels[5] = (255, 255, 0)
        cp.play_tone(600, 0.1)

    if -1 <= x <= 1 and -1 <= y <= 1:
        cp.pixels.fill((0, 50, 0))

    time.sleep(0.15)