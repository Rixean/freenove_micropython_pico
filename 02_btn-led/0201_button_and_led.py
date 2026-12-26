##############################################################################################
# Name: Button And LED
# Version: 0201
# Description: 
#   - Control external LED using a push button and de pi pico microcontroller
#   - LED turns on when button is pressed and turns off when released
#   - This script uses interupts to drive the led and should be more energy efficient
#     compared to running an indefinite loop while polling the fisical button pin
##############################################################################################
from machine import Pin
import time

# initialize used components
led = Pin(15, Pin.OUT) # out to send 3.3v to led
btn = Pin(13, Pin.IN) # in to receive 3.3v from 3.3v pin and 0v when button pressed

# from here I introduce a variable and interupts to skip polling of a phisical pin
btn_pressed = False # set button status as not pressed
led.value(0) # start program with led off

# toggle led function based on status of button
def toggle_led():
    try:
        global btn_pressed

        if not btn_pressed:
            led.value(0)
        else:
            led.value(1)
    except:
        pass

    # reset interupt to trigger at button pin value change
    btn.irq(trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING, handler=set_btn_state_pressed)

# interupt handle function when button is pressed or released
def set_btn_state_pressed(pin):
    try:
        global btn_pressed

        if not btn_pressed:
            btn_pressed = True
        else:
            btn_pressed = False

        # disable irq after changing variable
        btn.irq(handler=None) 

        # toggle led and reset irq after changing variable state and removing irq
        toggle_led() 
    except:
        pass

# first initialization of interupt to trigger trigger at button pin value change
btn.irq(trigger=Pin.IRQ_FALLING | Pin.IRQ_RISING, handler=set_btn_state_pressed)


# try:
#     while True:
#         if btn_pressed:
#             led.value(1)
#         else:
#             led.value(0)
#             btn_pressed = False
# except:
#     pass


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

##############################################################################################
# Notes after deploying script to pico #
# - Script works as excpected, but if I repeatedly press the button really fast, the toggle
#   sequence changes, so pressing the button turns off the led and releasing it turns the led
#   on.
#   - Could this be because reapplying the interupts is actually interupted?
#   - It seems programming an indefinite while loop to poll the button pin is more reliable,
#     even though it would use more resources and significantly more power/electricity
