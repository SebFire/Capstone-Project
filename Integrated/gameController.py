# DEMO VERSION #

import vgamepad as vg
import keyboard
import sys
from threading import Thread
import time

class Controller():
    def __init__(self):
        self.controller = vg.VX360Gamepad()
        self.directInputs=["dpadD", "dpadL", "dpadU", "dpadR"]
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