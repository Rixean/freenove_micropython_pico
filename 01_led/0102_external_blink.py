###########################################################################################
# Name: External Blink
# Version: 0102
# Description: Make external pico led blink using micropython
###########################################################################################
import time             # import complete time/u_time for micropython module
from machine import Pin # import Pin function/attribute from machine module

# initialize external led object on pico
i_led = Pin(
        15,     # internal led on GP15
        Pin.OUT # set  pin mode to output (pin will output 3.3v as high/1)
        )
try:
    while True:
        i_led.value(1)  # set led to on
        time.sleep(0.5) # sleep/wait/paus execution for 0.5 seconds
        i_led.value(0)  # set led to off
        time.sleep(0.5) # sleep/wait/paus execution for 0.5 seconds
except:                 # execute code in exception block if error occurs in try block
    pass                # placeholder/empty statement

###########################################################################################
# Component list: pico, usb cable, breadboard, LED, Resistor, Jumper cable
# Component knowledge:
#   - Pico external LED on GP15 (recommended current 10mA -> Resistor > 110 Ohm needed)
#   - usb cable for initial data and power
#   - breadboard to connect external components
#   - Resistor, needed to prevent high current 220 Ohm (smallest resistor in kit)
#   - jumper cable to connect components  to breadboard
# CAUTION! Connecting 3.3v directly to GND without a strong enought resistor will cause
#          an excessivly high current that will heatup and burn the components on the pico
# Circuit: see readme
###########################################################################################

