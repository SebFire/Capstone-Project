import vgamepad as vg
import keyboard
import sys
from threading import Thread
import time

# creates virtual xbox 360 game controller
gp = vg.VX360Gamepad()

## Directional Pad Inputs
# Left d-pad input
def dpadL(gp, ge):
    if ge=='Victory':
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
    gp.update()
# Up d-pad input
def dpadU(gp, ge):
    if ge=='Pointing_Up':
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
    gp.update()
# Down d-pad input
def dpadD(gp, ge):
    if ge=='Open_Palm':
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
    gp.update()
# Right d-pad input
def dpadR(gp, ge):
    if ge=='Closed_Fist':
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)
    gp.update()

## Face Button Inputs
# A Button
def faceA(gp, ge):
    if ge=='Thumb_Up':
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
    gp.update()
# B Button
def faceB(gp, ge):
    if ge=='Thumb_Down':
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_B)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_B)
    gp.update()
# X Button
def faceX(gp):
    if keyboard.is_pressed("a"):
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_X)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_X)
    gp.update()
# Y Button
def faceY(gp):
    if keyboard.is_pressed("s"):
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_Y)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_Y)
    gp.update()

# Start Button
def start(gp, ge):
    if ge=='ILoveYou':
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_START)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_START)
    gp.update()
# Select Button
def select(gp, ge):
    if ge=='Open_Palm':
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK)
    gp.update()

## Soulder Buttons Input
# Left shoulder button
def lShoulder(gp):
    if keyboard.is_pressed("q"):
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER)
    gp.update()
# Right shoulder button
def rShoulder(gp):
    if keyboard.is_pressed("w"):
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER)
    gp.update()

## Thumb/Joystick Button Inputs
# Left Thumbstick
def lThumb(gp):
    if keyboard.is_pressed("d"):
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB)
    gp.update()
# Right Thumbstick
def rThumb(gp):
    if keyboard.is_pressed("f"):
        gp.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB)
    else:
        gp.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB)
    gp.update()

# def lTrigger(l=0):
#     gp.left_trigger(l)
#     gp.left_trigger_float(l)
# def rTrigger(r=0):
#     gp.right_trigger(r)
#     gp.right_trigger_float(r)
# def lStick(lx=0,ly=0):
#     gp.left_joystick(lx,ly)
#     gp.left_joystick_float(lx,ly)
# def rStick(rx=0,ry=0):
#     gp.right_joystick(rx,ry)
#     gp.right_joystick_float(rx,ry)

def clear():
    gp.reset()
    gp.update()

def exit():
    if keyboard.is_pressed("esc"):
        gp.reset()
        sys.exit()

if __name__ == "__main__":
    
    #lTrig=0, rTrig=0, lStX=0, lStY=0, rStX=0, rStY=0pip
    while True:
        Thread(target=dpadL(gp))
        Thread(target=dpadU(gp))
        Thread(target=dpadD(gp))
        Thread(target=dpadR(gp))
        Thread(target=faceA(gp))
        Thread(target=faceB(gp))
        Thread(target=faceX(gp))
        Thread(target=faceY(gp))
        Thread(target=start(gp))
        Thread(target=select(gp))
        Thread(target=rShoulder(gp))
        Thread(target=lShoulder(gp))
        Thread(target=rThumb(gp))
        Thread(target=lThumb(gp))
        # Thread(target=lTrigger(lTrig))
        # Thread(target=rTrigger(rTrig))
        # Thread(target=lStick(lStX,lStY))
        # Thread(target=rStick(rStX,rStY))
        Thread(target=exit())
        print(type(time.perf_counter() * 1000))