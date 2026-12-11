# Fully made by chat after deciding to support write then read with a delay in parent class

# How the sensor works is it sends an register write, then waits 0.15 ms and returns raw distance info to be converted
from i2c_device import I2CDevice

class Ultrasonic(I2CDevice):

  # Measurement parameters
  MEASUREMENT_CMD = 0x01
  MEASUREMENT_DELAY = 0.15
  MEASUREMENT_BYTES = 3

  def __init__(self, address=0x57):
    # Disable probing because it interferes with ultrasonic measurements
    super().__init__(address, checkDevice=False)

  # Read distance in centimeters
  def readDistance(self):

    data, ack = self.readRegister(self.MEASUREMENT_CMD,
                                  self.MEASUREMENT_BYTES,
                                  self.MEASUREMENT_DELAY)

    if ack:
      distance = int.from_bytes(data, "big")
      # divide by 10000 to get CM
      return distance / 10000.0
    else:
      raise RuntimeError("Could not read ultrasonic sensor")
