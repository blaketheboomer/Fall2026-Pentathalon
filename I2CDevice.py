import time
import board
import busio

# make a class varible instead of declaring in code.py and passing into parent class
  # the idea behind this is to obsure the I2C code and if someone wants to use it they can
  # The I2C object is instatited for use by all member classes this way.
  # The I2C objects SCL and SDA are set to the boards SDA and SCL pin respectivly
i2c = busio.I2C(board.SCL, board.SDA)

class I2CDevice:
  def __init__ (self, address):
    self.address = address

  # Expanded trylock function to have timeout
  def tryLock(self,timeOutNum):
    start = time.monotonic()
    
    while not self.i2c.try_lock():
      if time.monotonic() - start >= timeOutNum:
        raise RuntimeError("I2C lock timeout")
    
    
  def findDevice(self):
    self.tryLock(0.1)
    try:
      return self.i2c.probe(self.address)
    finally: 
      self.i2c.unlock()

    
    
