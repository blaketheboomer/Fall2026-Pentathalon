import time
import board
import busio
import struct

class I2CDevice:
  # make a class varible instead of declaring in code.py and passing into parent class
  # the idea behind this is to obsure the I2C code and if someone wants to use it they can
  # The I2C object is instatited for use by all member classes this way.
  # The I2C objects SCL and SDA are set to the boards SCL and SDA pin respectivly
  i2c = busio.I2C(board.SCL, board.SDA)

  def __init__(self, address, checkDevice=True):
    self.address = address
    if checkDevice:
      if self.findDevice():
        print("Device found at", hex(self.address))
      else:
        raise RuntimeError("Device not found at " + hex(self.address))

  # Packdata utility
  def packData(self, dataFormat, *values):
    return struct.pack(dataFormat, *values)

  # Unpack data utility
  def unpackData(self, dataFormat, data):
    return struct.unpack(dataFormat, data)
      
  # Expanded trylock function to have timeout
  def tryLock(self,timeOutNum):
    start = time.monotonic()
    
    while not self.i2c.try_lock():
      if time.monotonic() - start >= timeOutNum:
        raise RuntimeError("I2C lock timeout")
    
  # This is used to find a device
  def findDevice(self):
    self.tryLock(0.1)
    try:
      return self.i2c.probe(self.address)
    finally: 
      self.i2c.unlock()

  # This is used to write to a register
  def writeData(self,message,register):
    self.tryLock(0.1)
    try: 
      Data = bytes([register]) + bytes(message)
      self.i2c.writeto(self.address,Data)
      return True
    # writeto does not use a bool return so check for OSError
    except OSError as error:
      print("Write failed:", error)
      return False # add a return so higher level knows if failed
    finally:
        self.i2c.unlock()

  # Read Data ( no register specified)
  def readData(self,numBytes):
    self.tryLock(0.1)
    try: 
      # Allocate buffer
      data = bytearray(numBytes)
      self.i2c.readfrom_into(self.address,data)
      return data, True
    # readfrom_into does not use a bool return so check for OSError
    except OSError as error:
      print("Read failed:", error)
      return None, False # return nothing and false
    finally:
        self.i2c.unlock()

  # Read register specifes register to read from unlike read Data (I decided to update
  # this to include a delay condition, this delay condition was rewritten by chat, but makes sense
  # if delay then use write sleep read, else use writeto_then_readfrom
  def readRegister(self, register, numBytes, delay=0):
      self.tryLock(0.1)
  
      try:
          register = bytes([register])
          data = bytearray(numBytes)
  
          if delay == 0:
              self.i2c.writeto_then_readfrom(
                  self.address, register, data)
          else:
              self.i2c.writeto(self.address, register)
              time.sleep(delay)
              self.i2c.readfrom_into(self.address, data)
  
          return data, True
  
      except OSError as error:
          print("Read failed:", error)
          return None, False
  
      finally:
          self.i2c.unlock()
      
    

    
    
