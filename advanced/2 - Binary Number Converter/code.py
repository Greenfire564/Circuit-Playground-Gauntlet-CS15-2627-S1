import time
from adafruit_circuitplayground import cp

cp.pixels.brightness = 0.2
bits = []

while True:
    if len(bits) < 10:
        if cp.button_a:
            bits.append(0)
            cp.pixels[len(bits) - 1] = (0, 0, 0)
            print("Bits:", bits)
            time.sleep(0.25)

        if cp.button_b:
            bits.append(1)
            cp.pixels[len(bits) - 1] = (0, 255, 255)
            print("Bits:", bits)
            time.sleep(0.25)
    else:
        decimal = 0
        for bit in bits:
            decimal = decimal * 2 + bit
        print("Binary:", "".join(str(b) for b in bits))
        print("Decimal:", decimal)
        time.sleep(2.0)
        bits = []
        cp.pixels.fill((0, 0, 0))