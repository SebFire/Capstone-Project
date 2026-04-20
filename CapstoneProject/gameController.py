import vgamepad as vg
import keyboard
import sys
from threading import Thread
import time

class Controller():
    def __init__(self):
        self.controller = vg.VX360Gamepad()
        self.directInputs=["dpadD", "dpadL", "dpadU", "dpadR"]
        self.buttons = {
            "dpadL" : "LEFT",
            "dpadU" : "UP",
            "dpadD" : "DOWN",
            "dpadR" : "RIGHT",
            "A" : "Thumb_Up",
            "B" : "Thumb_Down",
            "X" : "Victory",
            "Y" : "ILoveYou",
            "R1" : "Point_Up",
            "R2" : "Point_Down",
            "L1" : "Open_Palm",
            "L2" : "NoGest",
            "start" : "NoGest",
            "select" : "NoGest",
            "R3" : "NoGest",
            "L3" : "NoGest"
        }
        self.Lstick = [0,0]
        self.Rstick = [0,0]
        self.buttonOutputs = {
            "dpadL" : vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT,
            "dpadU" : vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP,
            "dpadD" : vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN,
            "dpadR" : vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT,
            "A" : vg.XUSB_BUTTON.XUSB_GAMEPAD_A,
            "B" : vg.XUSB_BUTTON.XUSB_GAMEPAD_B,
            "X" : vg.XUSB_BUTTON.XUSB_GAMEPAD_X,
            "Y" : vg.XUSB_BUTTON.XUSB_GAMEPAD_Y,
            "R1" : vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER,
            "R2" : self.controller.right_trigger,
            "L1" : vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER,
            "L2" : self.controller.left_trigger,
            "start" : vg.XUSB_BUTTON.XUSB_GAMEPAD_START,
            "select" : vg.XUSB_BUTTON.XUSB_GAMEPAD_GUIDE,
            "R3" : vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB,
            "L3" : vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB
        }
        self.buttonFuncts={
            "dpadL" : self.buttonInput,
            "dpadU" : self.buttonInput,
            "dpadD" : self.buttonInput,
            "dpadR" : self.buttonInput,
            "A" : self.buttonInput,
            "B" : self.buttonInput,
            "X" : self.buttonInput,
            "Y" : self.buttonInput,
            "R1" : self.buttonInput,
            "R2" : self.triggerInputs,
            "L1" : self.buttonInput,
            "L2" : self.triggerInputs,
            "start" : self.buttonInput,
            "select" : self.buttonInput,
            "R3" : self.buttonInput,
            "L3" : self.buttonInput
        }
        self.pressButFuncts={
            "dpadL" : self.pressButton,
            "dpadU" : self.pressButton,
            "dpadD" : self.pressButton,
            "dpadR" : self.pressButton,
            "A" : self.pressButton,
            "B" : self.pressButton,
            "X" : self.pressButton,
            "Y" : self.pressButton,
            "R1" : self.pressButton,
            "R2" : self.pressTrigger,
            "L1" : self.pressButton,
            "L2" : self.pressTrigger,
            "start" : self.pressButton,
            "select" : self.pressButton,
            "R3" : self.pressButton,
            "L3" : self.pressButton
        }
        self.releaseButFuncts={
            "dpadL" : self.releaseButton,
            "dpadU" : self.releaseButton,
            "dpadD" : self.releaseButton,
            "dpadR" : self.releaseButton,
            "A" : self.releaseButton,
            "B" : self.releaseButton,
            "X" : self.releaseButton,
            "Y" : self.releaseButton,
            "R1" : self.releaseButton,
            "R2" : self.releaseTrigger,
            "L1" : self.releaseButton,
            "L2" : self.releaseTrigger,
            "start" : self.releaseButton,
            "select" : self.releaseButton,
            "R3" : self.releaseButton,
            "L3" : self.releaseButton
        }
     
    def setcInput(self, button, ges):
        self.buttons[button] = ges
    
    def setDirInputs(self, direc, inp):
        self.directInputs[direc] = inp
        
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
    
    def BTInputs(self, b, ge):
        self.buttonFuncts[b](b, ge)
    
    def buttonInput(self, b, ge):
        if ge==self.buttons[b]:
            self.controller.press_button(button=self.buttonOutputs[b])
        else:
            self.controller.release_button(button=self.buttonOutputs[b])
        self.controller.update()
        
    def triggerInputs(self, t, ge):
        if ge==self.buttons[t]:
            self.buttonOutputs[t](255)
        else:
            self.buttonOutputs[t](0)
        self.controller.update()
    
    def pressBTInputs(self, b):
        self.pressButFuncts[b](b)
        
    def pressButton(self, b):
        self.controller.press_button(button=self.buttonOutputs[b])
        self.controller.update()
    
    def pressTrigger(self, t):
        self.buttonOutputs[t](255)
        self.controller.update()
        
    def releaseBTInputs(self, b):
        self.releaseButFuncts[b](b)
        
    def releaseButton(self, b):
        self.controller.release_button(button=self.buttonOutputs[b])
        self.controller.update()
    
    def releaseTrigger(self, t):
        self.buttonOutputs[t](0)
        self.controller.update()
            
        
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
    
    def releaseDpad(self):
        self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_LEFT)
        self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
        self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
        self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)
        self.controller.update()
    
    ## Directional Pad Inputs
    # Left d-pad input
    # def dpadL(self, ge):
    #     if ge==self.buttons["dpadL"]:
    #         self.controller.press_button(button=4)
    #     else:
    #         self.controller.release_button(button=4)
    #     self.controller.update()
    # # Up d-pad input
    # def dpadU(self, ge):
    #     if ge==self.buttons["dpadU"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_UP)
    #     self.controller.update()
    # # Down d-pad input
    # def dpadD(self, ge):
    #     if ge==self.buttons["dpadD"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_DOWN)
    #     self.controller.update()
    # # Right d-pad input
    # def dpadR(self, ge):
    #     if ge==self.buttons["dpadR"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_DPAD_RIGHT)
    #     self.controller.update()

    # ## Face Button Inputs
    # # A Button
    # def faceA(self, ge):
    #     if ge==self.buttons["A"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_A)
    #     self.controller.update()
    # # B Button
    # def faceB(self, ge):
    #     if ge==self.buttons["B"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_B)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_B)
    #     self.controller.update()
    # # X Button
    # def faceX(self, ge):
    #     if ge == self.buttons["X"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_X)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_X)
    #     self.controller.update()
    # # Y Button
    # def faceY(self, ge):
    #     if ge == self.buttons["Y"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_Y)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_Y)
    #     self.controller.update()

    # # Start Button
    # def start(self, ge):
    #     if ge == self.buttons["start"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_START)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_START)
    #     self.controller.update()
    # # Select Button
    # def select(self, ge):
    #     if ge == self.buttons["select"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_BACK)
    #     self.controller.update()

    # ## Soulder Buttons Input
    # # Left shoulder button
    # def lShoulder(self, ge):
    #     if ge == self.buttons["L1"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_SHOULDER)
    #     self.controller.update()
    # # Right shoulder button
    # def rShoulder(self, ge):
    #     if ge == self.buttons["R1"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_SHOULDER)
    #     self.controller.update()
    # # Left trigger button
    # def lTrigger(self, ge):
    #     if ge == self.buttons["L2"]:
    #         self.controller.left_trigger(255)
    #     else:
    #         self.controller.left_trigger(0)
    #     self.controller.update()
    # # Right trigger button
    # def rTrigger(self, ge):
    #     if ge == self.buttons["R2"]:
    #         self.controller.left_trigger(255)
    #     else:
    #         self.controller.left_trigger(0)
    #     self.controller.update()

    # ## Thumb/Joystick Button Inputs
    # # Left Thumbstick
    # def lThumb(self, ge):
    #     if ge == self.buttons["L3"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_LEFT_THUMB)
    #     self.controller.update()
    # # Right Thumbstick
    # def rThumb(self, ge):
    #     if ge == self.buttons["R3"]:
    #         self.controller.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB)
    #     else:
    #         self.controller.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_RIGHT_THUMB)
    #     self.controller.update()

    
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


if __name__ == "__main__":
    gp = Controller()
    while True:
        x=2
        if keyboard.is_pressed("space"):
            if x == (1 or 2 or 3):
                print("true")
            else:
                print("false")
        else:
            gp.BTInputs("R2", "Thumb_U")
        if keyboard.is_pressed("a"):
            gp.BTInputs("A", "Thumb_Up")
        else:
            gp.BTInputs("A", "NoGest")
            # gp.dpadL("Open_Palm")
            # gp.faceA("Thumb_Up")
        gp.exit()