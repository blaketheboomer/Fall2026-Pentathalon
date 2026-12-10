# To Do, add encoder controls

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
    self.moveMotors("SPEED", 0, 0, 0, 0)
    voltage=self.readBatteryVoltage()
    print("Motor type intitialzed to ", motorType, " and battery voltage is currently ", voltage, "V")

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

  # Move Motors ( much more improved code by chat, condesed my code down alot)
  def moveMotors(self, movementSetting="SPEED",
                 value1=0, value2=0, value3=0, value4=0):

    if movementSetting == "SPEED":
        limit = 1000
        register = self.MOTOR_SPEED_REG

    elif movementSetting == "PWM":
        limit = 3600
        register = self.MOTOR_PWM_REG

    else:
        raise ValueError('Movement setting must be "SPEED" or "PWM"')

    # Check if out of bounds with really cool python function
    if any(not -limit <= value <= limit for value in
           (value1, value2, value3, value4)):
        raise ValueError("Motor values out of bounds: "
                         + str(-limit) + " to " + str(limit))

    # Convert motor values into bytes
    data = self.packData(">hhhh", value1, value2, value3, value4)

    # Write data to motor driver
    ack = self.writeData(data, register)

    if ack:
        self.movementSetting = movementSetting
    else:
        raise RuntimeError("Could not move motors")

  # Stop Motors
  def stopMotors(self):
      self.moveMotors(self.movementSetting, 0, 0, 0, 0)
  
  # Read motor battery voltage ( I dont care that much about this function so chat made the entire method without my effort)
  def readBatteryVoltage(self):
      data, ack = self.readRegister(self.MOTOR_BATVOLT_REG, 2)
  
      if ack:
          voltage = self.unpackData(">H", data)[0] / 10.0
          return voltage
      else:
          raise RuntimeError("Could not read battery voltage")


# Dead code I made but nice to refernce my logical steps vs Chats
  # # Set Motor Speed
  # def moveMotors(self,movementSetting="SPEED",value1, value2, value3, value4):
  #   if movementSetting == "SPEED":
  #     self.movementMode = movementSetting
  #     speedData = self.packData(">hhhh", value1, value2, value3, value4)
  #     if any(not -1000 <= value <= 1000 for value in (value1, value2, value3, value4)):
  #       raise ValueError("Motor PWM values must be between -1000 and 1000")
  #     ack = self.writeData(speedData,self.MOTOR_SPEED_REG)
  #   elif movementSetting == "PWM":
  #     self.movementSetting = "PWM"
  #     # Check if out of bounds with really cool python function
  #     if any(not -3600 <= value <= 3600 for value in (value1, value2, value3, value4)):
  #       raise ValueError("Motor PWM values must be between -3600 and 3600")
  #     pwmData = self.packData(">hhhh", value1, value2, value3, value4)
  #     ack = self.writeData(pwmData,self.MOTOR_PWM_REG)
  #   else:
  #     raise ValueError("Movement setting must be set to "SPEED" or "PWM")
  #
  # # stopMotors
  #   def stopMotors(self):
  #   if self.movementSetting == "SPEED":
  #     self.movementMode = ""
  #     speedData = self.packData(">hhhh", 0,0,0,0)
  #     ack = self.writeData(speedData,self.MOTOR_SPEED_REG)
  #   elif movementSetting == "PWM":
  #     self.movementSetting = "PWM"
  #     pwmData = self.packData(">hhhh", 0,0,0,0)
  #     ack = self.writeData(pwmData,self.MOTOR_PWM_REG)
  #   else:
  #     raise ValueError("Movement setting must be set to "SPEED" or "PWM")

  

  
    
    
    
    
