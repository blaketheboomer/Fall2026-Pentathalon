from i2c_device import I2CDevice

class MotorDriver(I2CDevice):
  def __init__(self, address=0x26)
    super().__init__(address)
