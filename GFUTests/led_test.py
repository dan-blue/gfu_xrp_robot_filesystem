from XRPLib.defaults import *
import time

# available variables frm defaults: left_motor, right_motor, drivetrain,
#      imu, rangefinder, reflectance, servo_one, boad, webserver
# Write your code Here


def test_leds():
    board.led_blink(3)
    time.sleep(1)
    board.led_off()
    time.sleep(2)
    

while (1):
    test_leds();