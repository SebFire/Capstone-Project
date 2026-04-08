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
            "Y" : "ILoveYou",
            "R1" : "NoGest",
            "R2" : "NoGest",
            "L1" : "NoGest",
            "L2" : "NoGest",
            "start" : "NoGest",
            "select" : "NoGest",
            "R3" : "NoGest",
            "L3" : "NoGest"
        }
        self.Lstick = [0,0]
        self.Rstick = [0,0]
     
    def setInput(self, button, ges):
        self.buttons[button] = ges
        
    def getController(self):
        return self.controller

    def getInput(self, button):
        return self.buttons[button]
    
    def getButton(self, ges):
        l = ""
        for i in self.buttons:
            if self.buttons[i]==ges:
                l = f"{l} {i}"
        if not l:
            return " None"
        return l
    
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
        if ge == self.buttons["start"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_START)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_START)
        self.controller.update()
    # Select Button
    def select(self, ge):
        if ge == self.buttons["select"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK)
        self.controller.update()

    ## Soulder Buttons Input
    # Left shoulder button
    def lShoulder(self, ge):
        if ge == self.buttons["L1"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER)
        self.controller.update()
    # Right shoulder button
    def rShoulder(self, ge):
        if ge == self.buttons["R1"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER)
        self.controller.update()
    # Left trigger button
    def lTrigger(self, ge):
        if ge == self.buttons["L2"]:
            self.controller.left_trigger(255)
        else:
            self.controller.left_trigger(0)
        self.controller.update()
    # Right trigger button
    def rTrigger(self, ge):
        if ge == self.buttons["R2"]:
            self.controller.left_trigger(255)
        else:
            self.controller.left_trigger(0)
        self.controller.update()

    ## Thumb/Joystick Button Inputs
    # Left Thumbstick
    def lThumb(self, ge):
        if ge == self.buttons["L3"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB)
        self.controller.update()
    # Right Thumbstick
    def rThumb(self, ge):
        if ge == self.buttons["R3"]:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB)
        else:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB)
        self.controller.update()

    
    # def lStick(lx=0,ly=0):
    #     self.left_joystick(lx,ly)
    #     self.left_joystick_float(lx,ly)
    # def rStick(rx=0,ry=0):
    #     self.right_joystick(rx,ry)
    #     self.right_joystick_float(rx,ry)
    
    def pressDpad(self, d):
        if d==3:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)
        elif d==2:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
        elif d==1:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
        elif d==0:
            self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
        self.controller.update()
    
    def releaseDpad(self, d):
        if d==3:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)
        elif d==2:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
        elif d==1:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
        elif d==0:
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
        elif d=="all":
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
            self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)
        self.controller.update()

    def clear(self):
        self.controller.reset()
        self.controller.update()

    def exit(self):
        if keyboard.is_pressed("esc"):
            self.controller.reset()
            sys.exit()




# OUTDATED
# if __name__ == "__main__":
    # creates virtual xbox 360 game controller
    # gp = vg.VX360Gamepad()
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