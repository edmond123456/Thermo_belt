# Import necessary modules
import PicoRobotics
import utime
from machine import Pin 
import bluetooth
from ble_simple_peripheral import BLESimplePeripheral

board = PicoRobotics.KitronikPicoRobotics()
direction = "f"
direction2 = "r"
signal_pin = Pin(10, Pin.OUT)
signal_pin.value(0)
power = 100

# Create a Bluetooth Low Energy (BLE) object
ble = bluetooth.BLE()

# Create an instance of the BLESimplePeripheral class with the BLE object
sp = BLESimplePeripheral(ble)

# Create a Pin object for the onboard LED, configure it as an output
led = Pin("LED", Pin.OUT)

# Initialize the LED state to 0 (off)
led_state = 0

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

# Define a callback function to handle received data
def on_rx(data):
    print("Data received: ", data)  # Print the received data
    global led_state  # Access the global variable led_state
    if data == b'toggle\r\n':  # Check if the received data is "toggle"
        led.value(not led_state)  # Toggle the LED state (on/off)
        led_state = 1 - led_state  # Update the LED state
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
                    #turn_off()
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
                    signal_pin.value(0)
                    utime.sleep_ms(duration)
                line = file.readline()  # Read the next line
                
            turn_off()
            signal_pin.value(0)
            led.value(not led_state)  # Toggle the LED state (on/off)
            led_state = 1 - led_state

# Start an infinite loop
while True:
    if sp.is_connected():  # Check if a BLE connection is established
        sp.on_write(on_rx)  # Set the callback function for data reception

