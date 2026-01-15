#Use the two proximity sensors to measure proximity (the inverse of distance)
# to a reflective object
#If proximity is less than "threshold", turn on the motor on that side
from XRPLib.defaults import *
from GFULib.defaults import *
import time

print("Proximity Test")

print(f"{proximity_left.isConnected()=}")
print(f"{proximity_right.isConnected()=}")
values = proximity_left.get_ID()
print(f"proximity_left ID = {values:x}")
values = proximity_right.get_ID()
print(f"proximity_right ID = {values:x}")

threshold = 100		#Close than this, and it turns on the motor
motor_effort_on = 0.5	#Effort to send to motor to cause turning
while (True):
    value2 = proximity_left.get_proximity()
    value1 = proximity_right.get_proximity()
    print(f"proximity [left] [right]: [{value2:6d}] [{value1:6d}]")
    if (value1 > threshold):
        right_motor.set_effort(motor_effort_on)
    else:
        right_motor.set_effort(0)
    if (value2 > threshold):
        left_motor.set_effort(motor_effort_on)
    else:
        left_motor.set_effort(0)
    time.sleep(0.1)
    
