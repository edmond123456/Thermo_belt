#AllMotorTest.py
# test code that ramps each motor 0-100-0 then changes direction and does it again.
#all motors run at once, but with staggered timings

import PicoRobotics
import utime
import machine

# Set GPIO 10 as an input pin
pin = machine.Pin(10, machine.Pin.IN,machine.Pin.PULL_DOWN)
# Initialize board class
board = PicoRobotics.KitronikPicoRobotics()

direction = "r"
direction2 = "f"
power = 80

while True:
    # Read the value of GPIO 10
    value = pin.value()
    print("GPIO 10 value:", value)

    if value == 1:
        board.motorOn(1, direction, power)
        board.motorOn(2, direction2, power)
        board.motorOn(3, direction, power)
        board.motorOn(4, direction2, power)
        
    if value == 0:
        board.motorOff(1)
        board.motorOff(2)
        board.motorOff(3)
        board.motorOff(4)