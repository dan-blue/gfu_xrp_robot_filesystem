#from XRPLib.defaults import *
from machine import Pin, ADC
import time

class Vin:

    _DEFAULT_VIN_INSTANCE = None

    @classmethod
    def get_default_vin(cls):
        """
        Get the default XRP vin instance. This is a singleton, so only one instance of vin will ever exist.
        """
        if cls._DEFAULT_VIN_INSTANCE is None:
            cls._DEFAULT_VIN_INSTANCE = cls()
        return cls._DEFAULT_VIN_INSTANCE

    def __init__(self):
        """
        A basic class for using the Vin ADC.
        Use the ADC pin (28) for Vin measurements
        """
        self.adc = ADC(Pin(28))
        
    def vin_check(self) -> float:
        self.value = self.adc.read_u16() # read value, 0-65535 across voltage range 0.0v - 3.3v
        # Get the percentage of peak, multiply by the 3.3V peak, 
        # and then multiple by 4 for the voltage divider - This yields the input voltage
        self.voltage = (self.value/65536) * 3.3 * 4
        if self.voltage < 5:
            print("*******************************************")
            print(f"**  BATTERIES ARE LOW!!! Vin: {self.voltage}  **")
            print("*******************************************")
        return self.voltage
            