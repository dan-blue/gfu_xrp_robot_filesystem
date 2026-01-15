from machine import I2C, Pin
import time


class Proximity:
    VCNL4040_ADDR = 0x60

    UPPER = True
    LOWER = False

    # VCNL4040 Command Codes
    VCNL4040_ALS_CONF = 0x00
    VCNL4040_ALS_THDH = 0x01
    VCNL4040_ALS_THDL = 0x02
    VCNL4040_PS_CONF1 = 0x03  # Lower
    VCNL4040_PS_CONF2 = 0x03  # Upper
    VCNL4040_PS_CONF3 = 0x04  # Lower
    VCNL4040_PS_MS = 0x04  # Upper
    VCNL4040_PS_CANC = 0x05
    VCNL4040_PS_THDL = 0x06
    VCNL4040_PS_THDH = 0x07
    VCNL4040_PS_DATA = 0x08
    VCNL4040_ALS_DATA = 0x09
    VCNL4040_WHITE_DATA = 0x0A
    VCNL4040_INT_FLAG = 0x0B  # Upper
    VCNL4040_ID = 0x0C

    VCNL4040_ALS_IT_MASK = ~((1 << 7) | (1 << 6))
    VCNL4040_ALS_IT_80MS = 0
    VCNL4040_ALS_IT_160MS = (1 << 7)
    VCNL4040_ALS_IT_320MS = (1 << 6)
    VCNL4040_ALS_IT_640MS = (1 << 7) | (1 << 6)

    VCNL4040_ALS_PERS_MASK = ~((1 << 3) | (1 << 2))
    VCNL4040_ALS_PERS_1 = 0
    VCNL4040_ALS_PERS_2 = (1 << 2)
    VCNL4040_ALS_PERS_4 = (1 << 3)
    VCNL4040_ALS_PERS_8 = (1 << 3) | (1 << 2)

    VCNL4040_ALS_INT_EN_MASK = ~(1 << 1)
    VCNL4040_ALS_INT_DISABLE = 0
    VCNL4040_ALS_INT_ENABLE = (1 << 1)

    VCNL4040_ALS_SD_MASK = ~(1 << 0)
    VCNL4040_ALS_SD_POWER_ON = 0
    VCNL4040_ALS_SD_POWER_OFF = (1 << 0)

    VCNL4040_PS_DUTY_MASK = ~((1 << 7) | (1 << 6))
    VCNL4040_PS_DUTY_40 = 0
    VCNL4040_PS_DUTY_80 = (1 << 6)
    VCNL4040_PS_DUTY_160 = (1 << 7)
    VCNL4040_PS_DUTY_320 = (1 << 7) | (1 << 6)

    VCNL4040_PS_PERS_MASK = ~((1 << 5) | (1 << 4))
    VCNL4040_PS_PERS_1 = 0
    VCNL4040_PS_PERS_2 = (1 << 4)
    VCNL4040_PS_PERS_3 = (1 << 5)
    VCNL4040_PS_PERS_4 = (1 << 5) | (1 << 4)

    VCNL4040_PS_IT_MASK = ~((1 << 3) | (1 << 2) | (1 << 1))
    VCNL4040_PS_IT_1T = 0
    VCNL4040_PS_IT_15T = (1 << 1)
    VCNL4040_PS_IT_2T = (1 << 2)
    VCNL4040_PS_IT_25T = (1 << 2) | (1 << 1)
    VCNL4040_PS_IT_3T = (1 << 3)
    VCNL4040_PS_IT_35T = (1 << 3) | (1 << 1)
    VCNL4040_PS_IT_4T = (1 << 3) | (1 << 2)
    VCNL4040_PS_IT_8T = (1 << 3) | (1 << 2) | (1 << 1)

    VCNL4040_PS_SD_MASK = ~(1 << 0)
    VCNL4040_PS_SD_POWER_ON = 0
    VCNL4040_PS_SD_POWER_OFF = (1 << 0)

    VCNL4040_PS_HD_MASK = ~(1 << 3)
    VCNL4040_PS_HD_12_BIT = 0
    VCNL4040_PS_HD_16_BIT = (1 << 3)

    VCNL4040_PS_INT_MASK = ~((1 << 1) | (1 << 0))
    VCNL4040_PS_INT_DISABLE = 0
    VCNL4040_PS_INT_CLOSE = (1 << 0)
    VCNL4040_PS_INT_AWAY = (1 << 1)
    VCNL4040_PS_INT_BOTH = (1 << 1) | (1 << 0)

    VCNL4040_PS_SMART_PERS_MASK = ~(1 << 4)
    VCNL4040_PS_SMART_PERS_DISABLE = 0
    VCNL4040_PS_SMART_PERS_ENABLE = (1 << 4)

    VCNL4040_PS_AF_MASK = ~(1 << 3)
    VCNL4040_PS_AF_DISABLE = 0
    VCNL4040_PS_AF_ENABLE = (1 << 3)

    VCNL4040_PS_TRIG_MASK = ~(1 << 2)
    VCNL4040_PS_TRIG_TRIGGER = (1 << 2)

    VCNL4040_WHITE_EN_MASK = ~(1 << 7)
    VCNL4040_WHITE_ENABLE = 0
    VCNL4040_WHITE_DISABLE = (1 << 7)

    VCNL4040_PS_MS_MASK = ~(1 << 6)
    VCNL4040_PS_MS_DISABLE = 0
    VCNL4040_PS_MS_ENABLE = (1 << 6)

    VCNL4040_LED_I_MASK = ~((1 << 2) | (1 << 1) | (1 << 0))
    VCNL4040_LED_50MA = 0
    VCNL4040_LED_75MA = (1 << 0)
    VCNL4040_LED_100MA = (1 << 1)
    VCNL4040_LED_120MA = (1 << 1) | (1 << 0)
    VCNL4040_LED_140MA = (1 << 2)
    VCNL4040_LED_160MA = (1 << 2) | (1 << 0)
    VCNL4040_LED_180MA = (1 << 2) | (1 << 1)
    VCNL4040_LED_200MA = (1 << 2) | (1 << 1) | (1 << 0)

    VCNL4040_INT_FLAG_ALS_LOW = (1 << 5)
    VCNL4040_INT_FLAG_ALS_HIGH = (1 << 4)
    VCNL4040_INT_FLAG_CLOSE = (1 << 1)
    VCNL4040_INT_FLAG_AWAY = (1 << 0)

    _DEFAULT_RIGHT_PROXIMITY_INSTANCE = None
    _DEFAULT_LEFT_PROXIMITY_INSTANCE = None

    @classmethod
    def get_default_proximity(cls, index: int = 1):
        """
        Get one of the default proximity instances. These are singletons, so only one instance of each of these will ever exist.
        Raises an exception if an invalid index is requested.

        :param index: The index of the proximity to get; 1 for right, 2 for left
        :type index: int
        """
        if index == 1:
            if cls._DEFAULT_RIGHT_PROXIMITY_INSTANCE is None:
                cls._DEFAULT_RIGHT_PROXIMITY_INSTANCE = cls(0, 21, 20, 400_000)
            proximity = cls._DEFAULT_RIGHT_PROXIMITY_INSTANCE
        elif index == 2:
            if cls._DEFAULT_LEFT_PROXIMITY_INSTANCE is None:
                cls._DEFAULT_LEFT_PROXIMITY_INSTANCE = cls(1, 19, 18, 400_000)
            proximity = cls._DEFAULT_LEFT_PROXIMITY_INSTANCE
        else:
            return Exception("Invalid proximity index")
        return proximity

    def __init__(self, i2c_channel, sclpin, sdapin, frequency):
        # I2C values
        self.i2c = I2C(i2c_channel, scl=Pin(sclpin), sda=Pin(sdapin), freq=frequency)
        if self.isConnected() is True:
            self.setLEDCurrent(200)  # Max IR LED current
        self.setIRDutyCycle(40)  # Highest Duty cycle
        self.setProxIntegrationTime(8)  # Max Integration time
        self.setProxResolution(16)  # Set to 16-bit output
        self.enableSmartPersistence()  # Turn on smart persistence
        self.powerOnProximity()  # Turn on proximity sensing
        #self.update_timer = Timer(-1)  # Create timer

    # Given a register, read it, mask it, and then set the thing
    # commandHeight is used to select between the upper or lower byte of command register
    # Example:
    # Write dutyValue into PS_CONF1, lower byte, using the Duty_Mask
    # bitMask(VCNL4040_PS_CONF1, LOWER, VCNL4040_PS_DUTY_MASK, dutyValue)
    def bitMask(self, commandAddress, commandHeight, mask, thing):
        # Grab current register context
        if commandHeight == self.LOWER:
            registerContents = self.readCommandLower(commandAddress)
        else:
            registerContents = self.readCommandUpper(commandAddress)

        # Zero-out the portions of the register we're interested in
        registerContents &= mask

        # Mask in new thing
        registerContents |= thing

        # Change contents
        if commandHeight == self.LOWER:
            self.writeCommandLower(commandAddress, registerContents)
        else:
            self.writeCommandUpper(commandAddress, registerContents)

    # Test to see if the device is responding
    def isConnected(self):
        retval = False
        my_id = self.get_ID()
        if my_id == 0x0186:
            retval = True
        return retval

    # Set the duty cycle of the IR LED. The higher the duty
    # ratio, the faster the response time achieved with higher power
    # consumption. For example, PS_Duty = 1/320, peak IRED current = 100 mA,
    # averaged current consumption is 100 mA/320 = 0.3125 mA.
    def setIRDutyCycle(self, dutyValue):
        if dutyValue > 320 - 1:
            dutyValue = self.VCNL4040_PS_DUTY_320
        elif dutyValue > 160 - 1:
            dutyValue = self.VCNL4040_PS_DUTY_160
        elif dutyValue > 80 - 1:
            dutyValue = self.VCNL4040_PS_DUTY_80
        else:
            dutyValue = self.VCNL4040_PS_DUTY_40
        self.bitMask(self.VCNL4040_PS_CONF1, self.LOWER, self.VCNL4040_PS_DUTY_MASK, dutyValue)

    # Set the Prox interrupt persistance value
    # The PS persistence function (PS_PERS, 1, 2, 3, 4) helps to a
    # false trigger of the PS INT. It defines the amount of
    # consecutive hits needed in order for a PS interrupt event to be triggered.
    def setProxInterruptPersistance(self, persValue):
        self.bitMask(self.VCNL4040_PS_CONF1, self.LOWER, self.VCNL4040_PS_PERS_MASK, persValue)

    # Set the Ambient interrupt persistance value

    # The ALS persistence function (ALS_PERS, 1, 2, 4, 8) helps to a
    # false trigger of the ALS INT. It defines the amount of
    # consecutive hits needed in order for a ALS interrupt event to be triggered.
    def setAmbientInterruptPersistance(self, persValue):
        self.bitMask(self.VCNL4040_ALS_CONF, self.LOWER, self.VCNL4040_ALS_PERS_MASK, persValue)

    def enableAmbientInterrupts(self):
        self.bitMask(self.VCNL4040_ALS_CONF, self.LOWER, self.VCNL4040_ALS_INT_EN_MASK, self.VCNL4040_ALS_INT_ENABLE)

    def disableAmbientInterrupts(self):
        self.bitMask(self.VCNL4040_ALS_CONF, self.LOWER, self.VCNL4040_ALS_INT_EN_MASK, self.VCNL4040_ALS_INT_DISABLE)

    # Power on or off the ambient light sensing portion of the sensor
    def powerOnAmbient(self):
        self.bitMask(self.VCNL4040_ALS_CONF, self.LOWER, self.VCNL4040_ALS_SD_MASK, self.VCNL4040_ALS_SD_POWER_ON)

    def powerOffAmbient(self):
        self.bitMask(self.VCNL4040_ALS_CONF, self.LOWER, self.VCNL4040_ALS_SD_MASK, self.VCNL4040_ALS_SD_POWER_OFF)

    # Sets the integration time for the ambient light sensor
    def setAmbientIntegrationTime(self, timeValue):
        if timeValue > 640 - 1:
            timeValue = self.VCNL4040_ALS_IT_640MS
        elif timeValue > 320 - 1:
            timeValue = self.VCNL4040_ALS_IT_320MS
        elif timeValue > 160 - 1:
            timeValue = self.VCNL4040_ALS_IT_160MS
        else:
            timeValue = self.VCNL4040_ALS_IT_80MS
        self.bitMask(self.VCNL4040_ALS_CONF, self.LOWER, self.VCNL4040_ALS_IT_MASK, timeValue)

    # Sets the integration time for the proximity sensor
    def setProxIntegrationTime(self, timeValue):
        if timeValue > 8 - 1:
            timeValue = self.VCNL4040_PS_IT_8T
        elif timeValue > 4 - 1:
            timeValue = self.VCNL4040_PS_IT_4T
        elif timeValue > 3 - 1:
            timeValue = self.VCNL4040_PS_IT_3T
        elif timeValue > 2 - 1:
            timeValue = self.VCNL4040_PS_IT_2T
        else:
            timeValue = self.VCNL4040_PS_IT_1T
        self.bitMask(self.VCNL4040_PS_CONF1, self.LOWER, self.VCNL4040_PS_IT_MASK, timeValue)

    # Power on the prox sensing portion of the device
    def powerOnProximity(self):
        self.bitMask(self.VCNL4040_PS_CONF1, self.LOWER, self.VCNL4040_PS_SD_MASK, self.VCNL4040_PS_SD_POWER_ON)

    # Power off the prox sensing portion of the device
    def powerOffProximity(self):
        self.bitMask(self.VCNL4040_PS_CONF1, self.LOWER, self.VCNL4040_PS_SD_MASK, self.VCNL4040_PS_SD_POWER_OFF)

    # Sets the proximity resolution
    def setProxResolution(self, resolutionValue):
        if resolutionValue > 16 - 1:
            resolutionValue = self.VCNL4040_PS_HD_16_BIT
        else:
            resolutionValue = self.VCNL4040_PS_HD_12_BIT
        self.bitMask(self.VCNL4040_PS_CONF2, self.UPPER, self.VCNL4040_PS_HD_MASK, resolutionValue)

    # Sets the proximity interrupt type
    def setProxInterruptType(self, interruptValue):
        self.bitMask(self.VCNL4040_PS_CONF2, self.UPPER, self.VCNL4040_PS_INT_MASK, interruptValue)

    # Enable smart persistance
    # To accelerate the PS response time, smart
    # persistence prevents the misjudgment of proximity sensing
    # but also keeps a fast response time.
    def enableSmartPersistence(self):
        self.bitMask(self.VCNL4040_PS_CONF3, self.LOWER, self.VCNL4040_PS_SMART_PERS_MASK, self.VCNL4040_PS_SMART_PERS_ENABLE)

    def disableSmartPersistence(self):
        self.bitMask(self.VCNL4040_PS_CONF3, self.LOWER, self.VCNL4040_PS_SMART_PERS_MASK, self.VCNL4040_PS_SMART_PERS_DISABLE)

    # Enable active force mode
    # An extreme power saving way to use PS is to apply PS active force mode.
    # Anytime host would like to request one proximity measurement,
    # enable the active force mode. This
    # triggers a single PS measurement, which can be read from the PS result registers.
    # VCNL4040 stays in standby mode constantly.
    def enableActiveForceMode(self):
        self.bitMask(self.VCNL4040_PS_CONF3, self.LOWER, self.VCNL4040_PS_AF_MASK, self.VCNL4040_PS_AF_ENABLE)

    def disableActiveForceMode(self):
        self.bitMask(self.VCNL4040_PS_CONF3, self.LOWER, self.VCNL4040_PS_AF_MASK, self.VCNL4040_PS_AF_DISABLE)

    # Set trigger bit so sensor takes a force mode measurement and returns to standby
    def takeSingleProxMeasurement(self):
        self.bitMask(self.VCNL4040_PS_CONF3, self.LOWER, self.VCNL4040_PS_TRIG_MASK, self.VCNL4040_PS_TRIG_TRIGGER)

    # Enable the white measurement channel
    def enableWhiteChannel(self):
        self.bitMask(self.VCNL4040_PS_MS, self.UPPER, self.VCNL4040_WHITE_EN_MASK, self.VCNL4040_WHITE_ENABLE)

    def disableWhiteChannel(self):
        self.bitMask(self.VCNL4040_PS_MS, self.UPPER, self.VCNL4040_WHITE_EN_MASK, self.VCNL4040_WHITE_DISABLE)

    # Enable the proximity detection logic output mode
    # When this mode is selected, the INT pin is pulled low when an object is
    # close to the sensor (value is above high
    # threshold) and is reset to high when the object moves away (value is
    # below low threshold). Register: PS_THDH / PS_THDL
    # define where these threshold levels are set.
    def enableProxLogicMode(self):
        self.bitMask(self.VCNL4040_PS_MS, self.UPPER, self.VCNL4040_PS_MS_MASK, self.VCNL4040_PS_MS_ENABLE)

    def disableProxLogicMode(self):
        self.bitMask(self.VCNL4040_PS_MS, self.UPPER, self.VCNL4040_PS_MS_MASK, self.VCNL4040_PS_MS_DISABLE)

    # Set the IR LED sink current to one of 8 settings
    def setLEDCurrent(self, currentValue):
        if currentValue > 200 - 1:
            currentValue = self.VCNL4040_LED_200MA
        elif currentValue > 180 - 1:
            currentValue = self.VCNL4040_LED_180MA
        elif currentValue > 160 - 1:
            currentValue = self.VCNL4040_LED_160MA
        elif currentValue > 140 - 1:
            currentValue = self.VCNL4040_LED_140MA
        elif currentValue > 120 - 1:
            currentValue = self.VCNL4040_LED_120MA
        elif currentValue > 100 - 1:
            currentValue = self.VCNL4040_LED_100MA
        elif currentValue > 75 - 1:
            currentValue = self.VCNL4040_LED_75MA
        else:
            currentValue = self.VCNL4040_LED_50MA
        self.bitMask(self.VCNL4040_PS_MS, self.UPPER, self.VCNL4040_LED_I_MASK, currentValue)

    # Set the proximity sensing cancelation value - helps reduce cross talk
    # with ambient light
    def setProxCancellation(self, cancelValue):
        self.writeCommand(self.VCNL4040_PS_CANC, cancelValue)

    # Value that ALS must go above to trigger an interrupt
    def setALSHighThreshold(self, threshold):
        self.writeCommand(self.VCNL4040_ALS_THDH, threshold)

    # Value that ALS must go below to trigger an interrupt
    def setALSLowThreshold(self, threshold):
        self.writeCommand(self.VCNL4040_ALS_THDL, threshold)

    # Value that Proximity Sensing must go above to trigger an interrupt
    def setProxHighThreshold(self, threshold):
        self.writeCommand(self.VCNL4040_PS_THDH, threshold)

    # Value that Proximity Sensing must go below to trigger an interrupt
    def setProxLowThreshold(self, threshold):
        self.writeCommand(self.VCNL4040_PS_THDL, threshold)

    # Read the Proximity value
    def get_proximity(self):
        return self.readCommand(self.VCNL4040_PS_DATA)

    # Read the Ambient light value
    def get_ambient(self):
        return self.readCommand(self.VCNL4040_ALS_DATA)

    # Read the White light value
    def get_white(self):
        return self.readCommand(self.VCNL4040_WHITE_DATA)

    # Read the sensors ID
    def get_ID(self):
        # result = self.readCommand(self.VCNL4040_ID)
        # integer = int.from_bytes(result, 'little')
        # return integer
        return self.readCommand(self.VCNL4040_ID)

    # Returns true if the prox value rises above the upper threshold
    def isClose(self):
        interruptFlags = self.readCommandUpper(self.VCNL4040_INT_FLAG)
        return bool(interruptFlags & self.VCNL4040_INT_FLAG_CLOSE)

    # Returns true if the prox value drops below the lower threshold
    def isAway(self):
        interruptFlags = self.readCommandUpper(self.VCNL4040_INT_FLAG)
        return bool(interruptFlags & self.VCNL4040_INT_FLAG_AWAY)

    # Returns true if the prox value rises above the upper threshold
    def isLight(self):
        interruptFlags = self.readCommandUpper(self.VCNL4040_INT_FLAG)
        return bool((interruptFlags & self.VCNL4040_INT_FLAG_ALS_HIGH))

    # Returns true if the ALS value drops below the lower threshold
    def isDark(self):
        interruptFlags = self.readCommandUpper(self.VCNL4040_INT_FLAG)
        return bool((interruptFlags & self.VCNL4040_INT_FLAG_ALS_LOW))

    # Reads two consecutive bytes from a given 'command code' location
    # Returns them as a single integer
    def readCommand(self, commandCode):
        result = self.i2c.readfrom_mem(self.VCNL4040_ADDR, commandCode, 2)
        integer = int.from_bytes(result, 'little')
        return integer

    # Write two bytes to a given command code location (8 bits)
    def writeCommand(self, commandCode, value):
        bytes_value = value.to_bytes(2, 'little')
        return self.i2c.writeto_mem(self.VCNL4040_ADDR, commandCode, bytes_value)

    # Given a command code (address) write to the lower byte without affecting the upper byte
    def writeCommandLower(self, commandCode, newValue):
        commandValue = self.readCommand(commandCode)
        commandValue &= 0xFF00  # Remove lower 8 bits
        commandValue |= newValue  # Mask in
        return self.writeCommand(commandCode, commandValue)

    # Given a command code (address) write to the upper byte without affecting the lower byte
    def writeCommandUpper(self, commandCode, newValue):
        commandValue = self.readCommand(commandCode)
        commandValue &= 0x00FF  # Remove upper 8 bits
        commandValue |= newValue << 8  # Mask in
        return self.writeCommand(commandCode, commandValue)

    # Given a command code (address) read the lower byte
    def readCommandLower(self, commandCode):
        commandValue = self.readCommand(commandCode)
        return commandValue & 0xFF

    # Given a command code (address) read the upper byte
    def readCommandUpper(self, commandCode):
        commandValue = self.readCommand(commandCode)
        return commandValue >> 8
