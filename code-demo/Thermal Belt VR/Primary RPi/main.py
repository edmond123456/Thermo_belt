#AllMotorTest.py
# test code that ramps each motor 0-100-0 then changes direction and does it again.
#all motors run at once, but with staggered timings

import PicoRobotics
import utime
import machine
import time

board = PicoRobotics.KitronikPicoRobotics()
direction = "f"
direction2 = "r"
button_pin = machine.Pin(12, machine.Pin.IN)
signal_pin = machine.Pin(10, machine.Pin.OUT)
signal_pin.value(0)
power = 100

def turn_off():
    board.motorOff(1)
    board.motorOff(2)
    board.motorOff(3)
    board.motorOff(4)
    
def turn_on():
    board.motorOn(1, direction, power)
    board.motorOn(2, direction2, power)
    board.motorOn(3, direction, power)
    board.motorOn(4, direction2, power)
    
try:
    while True:
        if button_pin.value() == 1:
            try:
                # Open the file in read mode
                with open("data.txt", "r") as file:
                    # Read and process each line of the file
                    line = file.readline()
                    while line:
                        # Process the line (e.g., print it)
                        cmd, duration = line.strip(',').split(",")
                        duration = int(float(duration)*1000)
                        if cmd == "Out":
                            print("Warm",duration)  # strip() removes leading and trailing whitespace
                            print("\n")
                            signal_pin.value(0)                    
                            turn_on()
                            utime.sleep_ms(duration) #ramp speed over 25x100ms => approx 2.5 second.
                        if cmd == "In":
                            print("Cold",duration)
                            print("\n")
                            signal_pin.value(1)
                            turn_off()
                            utime.sleep_ms(duration)
                        if cmd == "Off":
                            print("Off",duration)
                            print("\n")
                            turn_off()
                            utime.sleep_ms(duration)       
                        line = file.readline()  # Read the next line
                    turn_off()
                    signal_pin.value(0)
            except CSError as e:
                print("Error reading file:", e)
            
        time.sleep(0.1)
            
except KeyboardInterrupt:
    turn_off()
    signal_pin.value(0)

