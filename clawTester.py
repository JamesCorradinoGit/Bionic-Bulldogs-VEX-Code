#region VEXcode Generated Robot Configuration
from vex import *
import urandom
import math

# Brain should be defined by default
brain=Brain()

# Robot configuration code
motor_5 = Motor(Ports.PORT5, GearSetting.RATIO_18_1, False)
controller_1 = Controller(PRIMARY)


# wait for rotation sensor to fully initialize
wait(30, MSEC)


# Make random actually random
def initializeRandomSeed():
    wait(100, MSEC)
    random = brain.battery.voltage(MV) + brain.battery.current(CurrentUnits.AMP) * 100 + brain.timer.system_high_res()
    urandom.seed(int(random))
      
# Set random seed 
initializeRandomSeed()


def play_vexcode_sound(sound_name):
    # Helper to make playing sounds from the V5 in VEXcode easier and
    # keeps the code cleaner by making it clear what is happening.
    print("VEXPlaySound:" + sound_name)
    wait(5, MSEC)

# add a small delay to make sure we don't print in the middle of the REPL header
wait(200, MSEC)
# clear the console to make sure we don't have the REPL in the console
print("\033[2J")

#endregion VEXcode Generated Robot Configuration
# ------------------------------------------
# 
# 	Project:      VEXcode Project
#	Author:       VEX
#	Created:
#	Description:  drivetrain on motors 1234 and motor on 5
# 
# ------------------------------------------

# Library imports
from vex import *
import time

#max angle is x and min angle is y
motor_5.set_velocity(55, PERCENT)

motor_5.set_stopping(HOLD)
# Begin project code
while True:
    
    brain.screen.clear_screen()
    if controller_1.buttonR1.pressing():
        motor_5.spin(FORWARD)
    elif controller_1.buttonL1.pressing():
        motor_5.spin(REVERSE)
    else:
        motor_5.stop()
    brain.screen.set_cursor(1, 1)
    brain.screen.print(motor_5.position(DEGREES))
    wait(0.1,SECONDS)
