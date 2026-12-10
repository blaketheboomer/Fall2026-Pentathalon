# Bring in parent class resource file
from i2c_device import I2CDevice

# Set up inheritence
class MotorDriver(I2CDevice):

  MOTOR_TYPE = 0x01
  MOTOR_SPEED = 0x06
  MOTOR_PWM = 0x07
  MOTOR_BATVOLT = 0x08

  # for other registes see documentation (https://www.yahboom.net/study/MD520/14104?utm_source=chatgpt.com) Yes I used chat lol
  
  def __init__(self, address=0x26):
    # Initialize inherited  attributes
    super().__init__(address)
