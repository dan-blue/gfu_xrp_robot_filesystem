from XRPLib.defaults import *
from machine import Pin
import time

#8,9,17
red   = Pin(8, Pin.OUT)
green = Pin(9, Pin.OUT)
blue  = Pin(17, Pin.OUT)
delay =  .5

def main():
    value = 0
    while True:
        setColor(value)
        time.sleep(delay)
        value = value + 1

def setColor(value):
    if value & 0x04:
        red.value(1)
    else:
        red.value(0)
    if value & 0x02:
        green.value(1)
    else:
        green.value(0)
    if value & 0x01:
        blue.value(1)
    else:
        blue.value(0)
    
main()