###########################################################################################
# Name: Blink Internal
# Version: 0101
# Description: Make internal pico led blink using micropython
###########################################################################################
import time # import complete time/u_time for micropython module
from machine import Pin # import Pin function/attribute from machine module

# initialize internal led object on pico
i_led = Pin(
        25, # internal led on GP25
        Pin.OUT # set  pin mode to output (pin will output 3.3v as high/1)
        )
try:
    while True:
        i_led.value(1) # set led to on
        time.sleep(0.5) # sleep/wait/paus execution for 0.5 seconds
        i_led.value(0) # set led to off
        time.sleep(0.5) # sleep/wait/paus execution for 0.5 seconds
except: # execute code in exception block if error occurs in try block
    pass # placeholder/empty statement

###########################################################################################
# Component list: pico, usb cable
# Component knowledge: Pico internal LED on GP25, usb cable for initial data and power
# Circuit:
#  ┌──────────┐   
#  │ [>] (LED)│   
#  │          │   
#  │   Pico   │   
#  └──────────┘   
###########################################################################################

