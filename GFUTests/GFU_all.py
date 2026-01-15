from machine import Pin, ADC
from XRPLib.defaults import *
from GFULib.defaults import *
import time

# The color of the LED are assigned to these pins: for RGB: 8/9/17
red = Pin(8, Pin.OUT)
green = Pin(9, Pin.OUT)
blue = Pin(17, Pin.OUT)

color_from_value = {0b000: 'black',
             0b001: 'blue',
             0b010: 'green',
             0b011: 'cyan',
             0b100: 'red',
             0b101: 'magenta',
             0b110: 'yellow',
             0b111: 'white'
             }

# Create the reversed dictionary (value to key)
value_from_color = {v: k for k, v in color_from_value.items()}

def led_by_name(name):
    value = value_from_color[name]
    led_by_value(value)

def led_by_value(value):
    red.value(value & 0x04)
    green.value(value & 0x02)
    blue.value(value & 0x01)

# This is the pin that reads the system voltage
adc = ADC(Pin(28))
def read_voltage():
    value = adc.read_u16()         # read value, 0-65535 across voltage range 0.0v - 3.3v
    
    # Get the percentage of peak, multiply by the 3.3V peak, 
    # and then multiple by 4 for the voltage divider - This yield the input voltage
    voltage = (value/65536) * 3.3 * 4
    return voltage

def main():
    index = 0
    colorvals = [0,1,2,4]
    while True:
        # Go through black, blue, green, red
        value = colorvals[index]
        led_by_value(value)
        led_color = color_from_value[value]
        index = (index + 1) % 4

        # Get the color sensed by the color light sensor
        light_sensor_color = color.get_color()

        # Read the rangefinder
        dist = rangefinder.distance()

        # Read the heading of the IMU
        heading = imu.get_heading()
        pitch = imu.get_pitch()
        yaw = imu.get_yaw()
        roll = imu.get_roll()
        temp = imu.temperature()

        # Read left and right proximity sensors
        prox_left = proximity_left.get_proximity()
        prox_right = proximity_right.get_proximity()

        # Read voltage
        voltage = read_voltage()

        # Turn on motors if proximity is high
        if (prox_right > 100):
            right_motor.set_effort(min(1, prox_right/1000))
        else:
            right_motor.set_effort(0)
        if (prox_left > 100):
            left_motor.set_effort(min(1, prox_left/1000))
        else:
            left_motor.set_effort(0)
        right_speed = right_motor.get_speed()
        left_speed = left_motor.get_speed()

        print(f"head:{heading:6.2f}, dist:{dist:7.1f} proxL:{prox_left:5d} proxR:{prox_right:5d} spL:{left_speed:5.1f} spR:{right_speed:5.1f} volt:{voltage:2.1f} cIn:{light_sensor_color:7s} cOut:{led_color:7s} temp:{temp:3.0f}")
        time.sleep(.5)

main()
# This turns off the LED
led_by_name("black")
