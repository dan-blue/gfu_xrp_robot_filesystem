from machine import I2C, Pin
import binascii


class Color:
    colorname = {0: 'black',
                 1: 'blue',
                 2: 'green',
                 3: 'cyan',
                 4: 'red',
                 5: 'magenta',
                 6: 'yellow',
                 7: 'white'
                 }
    
    _DEFAULT_COLOR_INSTANCE = None
    OPT4048_ADDR = 0x44

    OPT4048_DEVICE_ID_ADDR = 0x11
    OPT4048_DEVICE_ID = 0x0821

    OPT4048_RANGE_2KLUX2 = 0x00
    OPT4048_RANGE_4KLUX5 = 0x01
    OPT4048_RANGE_9KLUX = 0x02
    OPT4048_RANGE_18KLUX = 0x03
    OPT4048_RANGE_36KLUX = 0x04
    OPT4048_RANGE_72KLUX = 0x05
    OPT4048_RANGE_144KLUX = 0x06
    OPT4048_RANGE_AUTO = 0x0C

    OPT4048_CONVERSION_TIME_600US = 0x00
    OPT4048_CONVERSION_TIME_1_0MS = 0x01
    OPT4048_CONVERSION_TIME_1_8MS = 0x02
    OPT4048_CONVERSION_TIME_3_4MS = 0x03
    OPT4048_CONVERSION_TIME_6_5MS = 0x04
    OPT4048_CONVERSION_TIME_12_7MS = 0x05
    OPT4048_CONVERSION_TIME_25MS = 0x06
    OPT4048_CONVERSION_TIME_50MS = 0x07
    OPT4048_CONVERSION_TIME_100MS = 0x08
    OPT4048_CONVERSION_TIME_200MS = 0x09
    OPT4048_CONVERSION_TIME_400MS = 0x0A
    OPT4048_CONVERSION_TIME_800MS = 0x0B

    OPT4048_OPERATION_MODE_POWER_DOWN = 0x00
    OPT4048_OPERATION_MODE_AUTO_ONE_SHOT = 0x01
    OPT4048_OPERATION_MODE_ONE_SHOT = 0x02
    OPT4048_OPERATION_MODE_CONTINUOUS = 0x03

    OPT4048_REGISTER_CONTROL_ADDR = 0x0A
    OPT4048_REGISTER_EXP_RES_CH0 = 0x00

    OPT4048_CIEMATRIX = [[.000234892992, -.0000189652390, .0000120811684, 0],
                         [.0000407467441, .000198958202, -.0000158848115, .00215],
                         [.0000928619404, -.0000169739553, .000674021520, 0],
                         [0, 0, 0, 0]
                         ]

    OPT4048_RGBMATRIX = [[3.2404542, -1.5371385, -0.4985314],
                         [-0.9692660, 1.8760108, 0.0415560],
                         [.0556434, -0.2040259, 1.0572252]
                         ]

    @classmethod
    def get_default_color(cls):
        """
        Get the color instance. This is a singleton, so only one instance of the color will ever exist.
        """
        if cls._DEFAULT_COLOR_INSTANCE is None:
            cls._DEFAULT_COLOR_INSTANCE = cls(0, 21, 20, 400_000)
        return cls._DEFAULT_COLOR_INSTANCE

    def __init__(self, i2c_channel, sclpin, sdapin, frequency):
        # I2C values
        self.i2c = I2C(i2c_channel, scl=Pin(sclpin), sda=Pin(sdapin), freq=frequency)
        if self.isConnected() is True:
            self.setBasicSetup()

    # Reads two consecutive bytes from an regAddr
    # Returns them as a single integer
    def readCommand(self, regAddr):
        result = self.i2c.readfrom_mem(self.OPT4048_ADDR, regAddr, 2)
        integer = int.from_bytes(result, 'big')
        return integer

    # Write two bytes to a given regAddr
    def writeCommand(self, regAddr, value):
        bytes_value = value.to_bytes(2, 'big')
        return self.i2c.writeto_mem(self.OPT4048_ADDR, regAddr, bytes_value)

    def isConnected(self):
        if self.getDeviceID() != self.OPT4048_DEVICE_ID:
            return False
        else:
            return True

    def getDeviceID(self):
        return self.readCommand(self.OPT4048_DEVICE_ID_ADDR)

    def setBasicSetup(self):
        self.setRange(self.OPT4048_RANGE_2KLUX2)
        #self.setRange(self.OPT4048_RANGE_AUTO)
        self.setConversionTime(self.OPT4048_CONVERSION_TIME_50MS)
        # self.setConversionTime(self.OPT4048_CONVERSION_TIME_800MS)
        self.setOperationMode(self.OPT4048_OPERATION_MODE_CONTINUOUS)

    def setRange(self, new_value):
        register = self.readCommand(self.OPT4048_REGISTER_CONTROL_ADDR)
        register = register & 0xC3FF
        register = register | ((new_value & 0x0F) << 10)
        self.writeCommand(self.OPT4048_REGISTER_CONTROL_ADDR, register)

    def getRange(self):
        value = self.readCommand(self.OPT4048_REGISTER_CONTROL_ADDR)
        value = value & ~0xC3FF
        value = value >> 10
        return value

    def setConversionTime(self, new_value):
        register = self.readCommand(self.OPT4048_REGISTER_CONTROL_ADDR)
        # print(f"Value read is " + hex(register))
        # print(f"The new conversion time is {new_value}")
        register = register & 0xFC30
        register = register | ((new_value & 0x0F) << 6)
        # print("Modifying it to " + hex(register))
        self.writeCommand(self.OPT4048_REGISTER_CONTROL_ADDR, register)

    def getConversionTime(self):
        value = self.readCommand(self.OPT4048_REGISTER_CONTROL_ADDR)
        value = value & ~0xFC30
        value = value >> 6
        return value

    def setOperationMode(self, new_value):
        register = self.readCommand(self.OPT4048_REGISTER_CONTROL_ADDR)
        register = register & 0xFFCF
        register = register | ((new_value & 0x03) << 4)
        self.writeCommand(self.OPT4048_REGISTER_CONTROL_ADDR, register)

    def getOperationMode(self):
        value = self.readCommand(self.OPT4048_REGISTER_CONTROL_ADDR)
        value = value & ~0xFFCF
        value = value >> 4
        return value

    def setQwake(self, new_value):
        register = self.readCommand(self.OPT4048_REGISTER_CONTROL_ADDR)
        register = register & 0x8000
        register = register | ((new_value & 0x01) << 15)
        self.writeCommand(self.OPT4048_REGISTER_CONTROL_ADDR, register)

    def getQwake(self):
        value = self.readCommand(self.OPT4048_REGISTER_CONTROL_ADDR)
        value = value & ~0x8000
        value = value >> 15
        return value

    def getAllChannelData(self):
        exponent = [0, 0, 0, 0]
        mantissa = [0, 0, 0, 0]
        values = []
        buf = self.i2c.readfrom_mem(self.OPT4048_ADDR, self.OPT4048_REGISTER_EXP_RES_CH0, 16)
        # print(binascii.hexlify(buf))
        for i in range(0, 4):
            exponent[i] = buf[i * 4] >> 4
            mantissa[i] = ((buf[i * 4] & 0xF) << 8) | buf[i * 4 + 1]
            values.append(mantissa[i] << exponent[i])
        # print(exponent)
        # print(mantissa)
        # print(values)
        return values

    def getXYZLux(self):
        x = 0
        y = 0
        z = 0
        values = self.getAllChannelData()
        for i in range(0, 4):
            x += values[i] * self.OPT4048_CIEMATRIX[i][0]
            y += values[i] * self.OPT4048_CIEMATRIX[i][1]
            z += values[i] * self.OPT4048_CIEMATRIX[i][2]
        # lux += values[i] * self.OPT4048_CIEMATRIX[i][3]
        # This is the same thing as the matrix - just a little faster
        # Like so very little that I have wasted more time typing this
        # than the sum total of the time saved.
        lux = values[1] * .00215
        return x, y, z, lux

    def getCIEx(self):
        x, y, z, lux = self.getXYZLux()
        if (x + y + z) == 0:
            return 0
        CIEx = x / (x + y + z)
        return CIEx

    def getCIEy(self):
        x, y, z, lux = self.getXYZLux()
        if (x + y + z) == 0:
            return 0
        CIEy = y / (x + y + z)
        return CIEy

    def getCIE(self):
        x, y, z, lux = self.getXYZLux()
        if (x + y + z) == 0:
            return 0, 0
        CIEx = x / (x + y + z)
        CIEy = y / (x + y + z)
        return CIEx, CIEy

    def getRGBLux(self):
        r = 0
        g = 0
        b = 0
        x, y, z, lux = self.getXYZLux()
        for i in range(0, 3):
            r += x * self.OPT4048_RGBMATRIX[0][i]
            g += y * self.OPT4048_RGBMATRIX[1][i]
            b += z * self.OPT4048_RGBMATRIX[2][i]
        return r, g, b, lux

    def get_color(self, blackThreshold = .15, redThreshold = .55, greenThreshold = .45, blueThreshold = .55):
        r, g, b, lux = self.getRGBLux()
        colorval = 0

        # Let's make sure we have enough light to call it something
        # this number is based solely off o the lux value, and is highly dependent on
        # the range setting
        if lux > blackThreshold:
            # Normalize to get rid of any negative numbers should they exist
            minimum = min(r, g, b)
            if minimum < 0:
                r += minimum
                g += minimum
                b += minimum
            total = r + g + b
            # Compute the percentage of each of red, green, and blue
            rpct = r/total
            gpct = g/total
            bpct = b/total
            #print(f"LUX[], PCT[r][g][b] = [{lux}], [{rpct}][{gpct}][{bpct}]")
            # Make sure we got something
            maximum = max(rpct, gpct, bpct)
            if maximum > 0:
                # Then add in red, green, or blue if the percentage value
                # is greater than the corresponding threshold
                if rpct > redThreshold:
                    colorval += 4
                if gpct > greenThreshold:
                    colorval += 2
                if bpct > blueThreshold:
                    colorval += 1
            # If we have enough lux - but none of the thresholds were achieved
            # Then our color is assumed to be white. Which is to say, that black
            # is the default color if we don't have enough light. But if we have enough
            # light, then white is the default color, until one or two of the colors are
            # beyond their thresholds. If you can figure out the thresholds well enough,
            # you might be able to get yellow and magenta and cyan working - but - that
            # is proving difficult - and we just need black/red/green/blue/white for the
            # robot project. 
            if colorval == 0:
                colorval = 7
        # Return the text of the color ("black", "red", "green", ... )
        return self.colorname[colorval]
