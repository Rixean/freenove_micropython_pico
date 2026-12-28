##############################################################################################
# Name: Table Lamp
# Version: 0202
# Description: 
#   - Control external LED using a push button and de pi pico microcontroller
#   - LED turns on when button is pressed and stays on till it's pressed again
#   - LED turns off when button is pressed and stays off till it's pressed again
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

def toggle_led():
    try:
        if led.value():
            led.value(0)
        else:
            led.value(1)
    except:
        pass

# interupt handle function when button is pressed
def set_btn_state_pressed(pin):
    try:
        time.sleep_ms(20) # function is executing because button was pressed (debounce)
        if not btn.value(): # if button still registers as pressed
            toggle_led() # toggle led
    except:
        pass

# first initialization of interupt to trigger only when button is pressed
# interupt will only trigger when button signal changes from high to low
btn.irq(trigger=Pin.IRQ_FALLING, handler=set_btn_state_pressed)

##############################################################################################
# freenove implementation as documentation #
# try:
#     while True:                        # infinite loop polling button pin
#         if not btn.value():            # check if button is pressed
#             time.sleep_ms(20)          # pause for 20 ms to wait for button vibration to end
#             if not btn.value():        # check if stabile button press is registered
#                 toggle_led() 
#                 while not btn.value(): # keep main loop from starting again 
#                     time.sleep_ms(20)  # while button is pressed
# except:
#     pass
#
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
