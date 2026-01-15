import time
from machine import Pin, time_pulse_us

class GFURangefinder:
    _DEFAULT_RANGEFINDER_INSTANCE = None
    @classmethod
    def get_default_rangefinder(cls):
            if cls._DEFAULT_RANGEFINDER_INSTANCE == None:
                cls._DEFAULT_RANGEFINDER_INSTANCE = cls("GP26", "GP27")
            return cls._DEFAULT_RANGEFINDER_INSTANCE
        
    ## example function call: distAhead = distance()
    
    def __init__(self, trigger_pin:str, echo_pin:str):
        self.trigger = Pin(trigger_pin, Pin.OUT)
        self.echo = Pin(echo_pin, Pin.IN)

        ## On our  robots, the pins are "GP26" and "GP27"
    
        self.ticks_per_cm = 20 / 2.54 / 12 / 0.65
    
    def distance(self) -> float:
           
        from machine import Pin
           
        distCM = -1
       
        
        def _delay_us(delay:int):
            start = time.ticks_us()
            while time.ticks_diff(time.ticks_us(), start) < delay:
                pass
       
        while (distCM < 0):
           
            self.trigger.value(0)
            _delay_us(5)
            self.trigger.value(1)
            _delay_us(10)
            self.trigger.value(0)
            
            distCM = (time_pulse_us(self.echo, 1, 20000) / 2) / 29.1

        return distCM / self.ticks_per_cm
