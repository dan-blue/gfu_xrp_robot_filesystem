#Read the voltage of the supply (from USB or batteries)
from machine import ADC, Pin
adc = ADC(Pin(28))     # create ADC object on ADC pin for VIN measuerment
import time

print();

while (True):

    value = adc.read_u16()         # read value, 0-65535 across voltage range 0.0v - 3.3v
    
    # Get the percentage of peak, multiply by the 3.3V peak, 
    # and then multiple by 4 for the voltage divider - This yield the input voltage
    voltage = (value/65536) * 3.3 * 4
    
    print (f"Voltage = {voltage}")
    time.sleep(0.1)