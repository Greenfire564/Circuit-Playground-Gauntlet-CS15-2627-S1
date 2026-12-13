import time
from adafruit_circuitplayground import cp

notes = [
    (262, 0.3),
    (262, 0.3),
    (392, 0.3),
    (392, 0.3),
    (440, 0.3),
    (440, 0.3),
    (392, 0.6),
    (349, 0.3),
    (349, 0.3),
    (330, 0.3),
    (330, 0.3),
    (294, 0.3),
    (294, 0.3),
    (262, 0.6),
]

while True:
    if cp.button_a or cp.button_b:
        for freq, duration in notes:
            cp.play_tone(freq, duration)
            time.sleep(0.05)
        time.sleep(0.3)

        #"Twinkle, Twinkle, Little Star" is da song