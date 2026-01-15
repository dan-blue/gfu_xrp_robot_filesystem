from XRPLib.defaults import *
from GFULib.defaults import *
import time

while (True):
#    distance_gfuRangefinder = gfurangefinder.distance()
#    time.sleep(0.1)
    distance_stockRangefinder = rangefinder.distance()

#    print(f"Range    Distance: {distance_stockRangefinder:.1f} (distance_gfuRangefinder says {distance_gfuRangefinder:.1f}")
    print(f"Range    Distance: {distance_stockRangefinder:.1f}")
    time.sleep(0.1)
