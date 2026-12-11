from i2c_device import I2CDevice

class LineFollower(I2CDevice):
  def __init__(self,address=0x78):
    super().__init__(address)

  def readSensors(self):
    data, ack = self.readRegister(0x01, 1)
    if ack:
      bits = [int(bit) for bit in f"{data[0]:08b}"]
    
      # remove the four useless bits and reverse order assuming mapped to line follower
      sensorInfo = bits[4:][::-1] 
      return sensorInfo
    else:
      raise RuntimeError("Could not read data") 
    
    
