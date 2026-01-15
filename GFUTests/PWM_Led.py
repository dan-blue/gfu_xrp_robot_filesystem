from XRPLib.defaults import *
from machine import Pin, PWM
import time

red   = PWM(Pin(8)) # This is ENC_A of Motor 4
green = PWM(Pin(9)) # This is ENC_B of Motor 4
blue  = PWM(Pin(17)) # This is S2_OUT - Servo 2

# As red and green are in the same slice (4A and 4B)
# (see 4.5.2 of the RP2040 datasheet)
# They share the same frequency, but can have different PWM values.
# Blue is in slice 0B - which shares with 0A - the other Servo
# Which - thankfully, we are not currently using
pwmmaxvalue = 65535
pwmfreq = 10000
step = 10
red.freq(pwmfreq)
green.freq(pwmfreq) # So this isn't necessary
blue.freq(pwmfreq)

delay =  1

def main():
    value = 0
    state = 0
    while True:
        value = value + step
        if value > pwmmaxvalue:
            value = 0;
            state = (state + 1) % 6
        setColor(state, value)
        time.sleep_us(delay)

def setColor(state, value):
    if state == 0: # Red Up
        red.duty_u16(gammaCorrect(value))
    if state == 1: # Blue Down
        blue.duty_u16(pwmmaxvalue-gammaCorrect(value))
    if state == 2: # Green Up
        green.duty_u16(gammaCorrect(value))
    if state == 3: # Red Down
        red.duty_u16(pwmmaxvalue-gammaCorrect(value))
    if state == 4: #Blue Up
        blue.duty_u16(gammaCorrect(value))
    if state == 5: # Green Down
        green.duty_u16(pwmmaxvalue-gammaCorrect(value))

def gammaCorrect(value):
    gamma = 2.8
    max_in = pwmmaxvalue
    max_out = pwmmaxvalue
    newval = (value / max_in ) ** gamma * max_out + 0.5
    return int(newval)
    
main()