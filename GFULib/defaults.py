from .proximity import Proximity
from .color import Color
from .gfurangefinder import GFURangefinder
from sys import exit
from sys import print_exception

try:
    gfurangefinder = GFURangefinder.get_default_rangefinder()
except Exception as e:
    print_exception(e)
    print("*****\nCannot find GFURangeFinder\n*****\n", e)
    exit(-1)
try:
    color = Color.get_default_color()
except Exception as e:
    print_exception(e)
    print("*****\nCannot find color sensor\n*****\n", e)
    exit(-1)
try:
    proximity_left  = Proximity.get_default_proximity(index=2)
except Exception as e:
    print_exception(e)
    print("*****\nCannot find Proximity Left\n*****\n", e)
    exit(-1)
try:
    proximity_right = Proximity.get_default_proximity(index=1)
except Exception as e:
    print_exception(e)
    print("*****\nCannot find Proximity Left\n*****\n", e)
    exit(-1)
