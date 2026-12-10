# Bring in parent class resource file
from i2c_device import I2CDevice

# Set up inheritence
class MotorDriver(I2CDevice):

  # Registers   # for other registers see documentation (https://www.yahboom.net/study/MD520/14104?utm_source=chatgpt.com) Yes I used chat lol
  MOTOR_TYPE_REG = 0x01
  MOTOR_SPEED_REG = 0x06
  MOTOR_PWM_REG= 0x07
  MOTOR_BATVOLT_REG = 0x08

  # Motor Types (we will only use 520 for this project but keep just incase)
  MOTOR_TYPES = {
    "520": 0x01,
    "310": 0x02,
    "TT_ENCODER": 0x03,
    "TT_NO_ENCODER": 0x04,
    "L520": 0x05
    }

  
  def __init__(self, address=0x26,motorType="520"):
    # Initialize inherited  attributes
    super().__init__(address)
    self.setMotorType(motorType)

  # Note All Yaboohm motors need to be the same
  def setMotorType(self,motorType="520"):
    if motorType not in self.MOTOR_TYPES:
      raise ValueError("Invalid motor type, must be on of the following: " +",".join(self.MOTOR_TYPES.keys()))
    ack = self.writeData([self.MOTOR_TYPES[motorType]}, self.MOTOR_TYPE_REG)
    if ack:
      self.motorType=self.MOTOR_TYPES[motorType]
      print("Motors set to ", motorType)
    else:
      raise RuntimeError("Could not set motor type")

  # Set Motor Speed
  def moveMotors(self,movementSetting="SPEED",value1, value2, value3, value4):
    if movementSetting == "SPEED":
      self.movementMode = movementSetting
      speeds = 
      ack = self.writeData(
    elif movementSetting == "PWM":
      self.movementSetting = movmentSetting
    else:
      raise ValueError("Movement setting must be set to "SPEED" or "PWM")
      
  # stopMotors

  

  

  
    
    
    
    
