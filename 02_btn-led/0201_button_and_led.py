##############################################################################################
# Name: Button And LED
# Version: 0201
# Description: 
#   - Control external LED using a push button and de pi pico microcontroller
#   - LED turns on when button is pressed and turns off when released
##############################################################################################
from machine import Pin
import time

# initialize used components
led = Pin(15, Pin.OUT) # out to send 3.3v to led
btn = Pin(13, Pin.IN) # in to receive 3.3v from 3.3v pin and 0v when button pressed

# from here I introduce a variable and interupts to skip polling of a phisical pin
btn_pressed = False # set button status as not pressed

# interupt handle function when button is pressed
def set_btn_state_pressed():
    global btn_pressed
    btn_pressed = True
    btn.irq(handler=None)

# main program loop
try:
    while True:
        if btn_pressed:
            led.value(1)
        else:
            led.value(0)
            btn_pressed = False
            btn.irq(trigger=Pin.IRQ_FALLING, handler=set_btn_state_pressed())
except:
    pass



##############################################################################################
# Component list:
#   - pico, usb cable breadboard, LED Resistor (R1: 220Ohm, R2-R3 2x 10KOhm)
#     jumper cables
# Component knowledge:
#   - Pico external LED on GP15 (Resistor > 110 Ohm needed)
#   - usb cable for initial/main data and power
#   - breadboard to connect external components
#   - Resistors:
#       - R1: 220 Ohm to limit current draw for LED
#       - R2: 10KOhm to limit current from 3.3v to GP13, while keeping voltage at 3.3v/HIGH
#       - R3: 10KOhm to limit voltage and a direct connection GP13-GND available
#   - jumper cable: connect components to breadboard
#   - push button: manage input of GP13 to activate LED automation by pico
#
# 3 essential parts in automatic control device
# - Input: Button
# - Control: Raspberry Pi Pico
# - Output: LED
##############################################################################################
