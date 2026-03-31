import vgamepad as vg
import keyboard
import sys
from threading import Thread
import time

class Controller():
    def __init__(self):
        self.controller = vg.VX360Gamepad()
        self.buttons = {
            "dpadL" : "Open_Palm",
            "dpadU" : "Point_Up",
            "dpadD" : "Point_Down",
            "dpadR" : "Closed_Fist",
            "A" : "Thumb_Up",
            "B" : "Thumb_Down",
            "X" : "Victory",
            "Y" : "ILoveYou"
        }
     
    def setInput(self, button, ges):
        self.buttons[button] = ges
        
    def getController(self):
        return self.controller

    def getInput(self, button):
        return self.buttons[button]
    
    def getButton(self, ges):
        for i in self.buttons:
            if self.buttons[i]==ges:
                return i
        return "None"
    
    ## Directional Pad Inputs
    # Left d-pad input
    def dpadL(self, ge):
        if ge==self.buttons["dpadL"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
        self.controller.update()
    # Up d-pad input
    def dpadU(self, ge):
        if ge==self.buttons["dpadU"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
        self.controller.update()
    # Down d-pad input
    def dpadD(self, ge):
        if ge==self.buttons["dpadD"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
        self.controller.update()
    # Right d-pad input
    def dpadR(self, ge):
        if ge==self.buttons["dpadR"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)
        self.controller.update()

    ## Face Button Inputs
    # A Button
    def faceA(self, ge):
        if ge==self.buttons["A"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
        self.controller.update()
    # B Button
    def faceB(self, ge):
        if ge==self.buttons["B"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_B)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_B)
        self.controller.update()
    # X Button
    def faceX(self, ge):
        if ge == self.buttons["X"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_X)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_X)
        self.controller.update()
    # Y Button
    def faceY(self, ge):
        if ge == self.buttons["Y"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_Y)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_Y)
        self.controller.update()

    # Start Button
    def start(self, ge):
        if ge=='s':
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_START)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_START)
        self.controller.update()
    # Select Button
    def select(self, ge):
        if ge=='t':
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK)
        self.controller.update()

    ## Soulder Buttons Input
    # Left shoulder button
    def lShoulder(self):
        if keyboard.is_pressed("q"):
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER)
        self.controller.update()
    # Right shoulder button
    def rShoulder(self):
        if keyboard.is_pressed("w"):
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER)
        self.controller.update()

    ## Thumb/Joystick Button Inputs
    # Left Thumbstick
    def lThumb(self):
        if keyboard.is_pressed("d"):
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB)
        self.controller.update()
    # Right Thumbstick
    def rThumb(self):
        if keyboard.is_pressed("f"):
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB)
        self.controller.update()

    # def lTrigger(l=0):
    #     self.left_trigger(l)
    #     self.left_trigger_float(l)
    # def rTrigger(r=0):
    #     self.right_trigger(r)
    #     self.right_trigger_float(r)
    # def lStick(lx=0,ly=0):
    #     self.left_joystick(lx,ly)
    #     self.left_joystick_float(lx,ly)
    # def rStick(rx=0,ry=0):
    #     self.right_joystick(rx,ry)
    #     self.right_joystick_float(rx,ry)

    def clear(self):
        self.controller.reset()
        self.controller.update()

    def exit(self):
        if keyboard.is_pressed("esc"):
            self.controller.reset()
            sys.exit()




# OUTDATED
if __name__ == "__main__":
    # creates virtual xbox 360 game controller
    gp = vg.VX360Gamepad()
    #lTrig=0, rTrig=0, lStX=0, lStY=0, rStX=0, rStY=0pip
    # while True:
        # Thread(target=dpadL(gp))
        # Thread(target=dpadU(gp))
        # Thread(target=dpadD(gp))
        # Thread(target=dpadR(gp))
        # Thread(target=faceA(gp))
        # Thread(target=faceB(gp))
        # Thread(target=faceX(gp))
        # Thread(target=faceY(gp))
        # Thread(target=start(gp))
        # Thread(target=select(gp))
        # Thread(target=rShoulder(gp))
        # Thread(target=lShoulder(gp))
        # Thread(target=rThumb(gp))
        # Thread(target=lThumb(gp))
        # Thread(target=lTrigger(lTrig))
        # Thread(target=rTrigger(rTrig))
        # Thread(target=lStick(lStX,lStY))
        # Thread(target=rStick(rStX,rStY))
        # Thread(target=exit(gp))
        # print(type(time.perf_counter() * 1000))