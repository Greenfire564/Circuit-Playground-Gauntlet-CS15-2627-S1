import random
import time
from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.2

while True:
    cp.pixels.fill((0, 0, 0))
    delay = random.uniform(1.5, 4.0)
    start = time.monotonic()
    early_loser = None

    while time.monotonic() - start < delay:
        if cp.button_a:
            early_loser = "Player A"
            break
        if cp.button_b:
            early_loser = "Player B"
            break
        time.sleep(0.01)

    if early_loser is not None:
        print(early_loser, "pressed too early and lost")
        cp.pixels.fill((255, 0, 0))
        time.sleep(2.0)
        continue

    cp.pixels.fill((255, 255, 255))
    winner = None

    while winner is None:
        if cp.button_a:
            winner = "Player A"
        elif cp.button_b:
            winner = "Player B"
        time.sleep(0.01)

    print(winner, "wins")
    if winner == "Player A":
        cp.pixels.fill((0, 255, 0))
    else:
        cp.pixels.fill((0, 0, 255))

    time.sleep(2.0)