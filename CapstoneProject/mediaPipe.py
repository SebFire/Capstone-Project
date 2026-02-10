import mediapipe as mp
import gameController
import pygame
import cv2
import time
import keyboard
from threading import Thread

cap = cv2.VideoCapture(0)
cv2.namedWindow("cam", cv2.WINDOW_NORMAL)
cv2.resizeWindow("cam", 400, 300)
g= gameController
# pygame.init()
# screen = pygame.display.set_mode((1000, 620))
# clock = pygame.time.Clock()
# dt=0
# player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
# c=pygame.joystick.Joystick(0)

BaseOptions = mp.tasks.BaseOptions
GestureRecognizer = mp.tasks.vision.GestureRecognizer
GestureRecognizerOptions = mp.tasks.vision.GestureRecognizerOptions
GestureRecognizerResult = mp.tasks.vision.GestureRecognizerResult
VisionRunningMode = mp.tasks.vision.RunningMode



# Takes the outputs from mediaPipe and turns it into controller inputs
def cOut(result=GestureRecognizerResult, output_image=mp.Image, timestamp_ms=int):
    gest=result.gestures
    
    if gest != []:
        gest = str(gest[0][0])
        b=gest.find('category_name=')+15
        e=len(gest)-2
        gest=gest[b:e]
        print(gest)
        Thread(target=g.dpadL(g.gp, gest))
        Thread(target=g.dpadU(g.gp, gest))
        Thread(target=g.dpadD(g.gp, gest))
        Thread(target=g.dpadR(g.gp, gest))
        Thread(target=g.faceA(g.gp, gest))
        Thread(target=g.faceB(g.gp, gest))
        # Thread(target=g.faceX(g.gp, gest))
        # Thread(target=g.faceY(g.gp, gest))
        Thread(target=g.start(g.gp, gest))
        # Thread(target=g.select(g.gp, gest))
        # Thread(target=g.rShoulder(g.gp, gest))
        # Thread(target=g.lShoulder(g.gp, gest))
        # Thread(target=g.rThumb(g.gp, gest))
        # Thread(target=g.lThumb(g.gp, gest))
    else:
        print("Handless") 
        g.clear()

# Sets the options of the recognition model
options = GestureRecognizerOptions(
    base_options=BaseOptions(model_asset_path='C:/Users/Sebastian/Documents/Visual Studio Code/CapstoneProject/gesture_recognizer.task'), # Replace with your file path
    running_mode=VisionRunningMode.LIVE_STREAM,
    num_hands=2,
    result_callback=cOut)

# Takes the current frame and initial time map the image and have the model recognize the gesture
def gestureRec(frame, t0):
    frame_timestamp_ms = int((time.perf_counter()*1000)-t0)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
    recognizer.recognize_async(mp_image, frame_timestamp_ms)
    
# def display():
#     global dt
#     screen.fill("black")    
#     pygame.draw.circle(screen, "red", player_pos, 40)
    
#     (xd,yd) = c.get_hat(0)
#     a=c.get_button(0)
#     b=c.get_button(1)
#     x=c.get_button(2)
#     y=c.get_button(3)
#     lS=c.get_button(4)
#     rS=c.get_button(5)
#     select=c.get_button(6)
#     start=c.get_button(7)
#     lT=c.get_button(8)
#     rT=c.get_button(9)
        
#     if yd==1:
#         player_pos.y -= 300 * dt
#     if yd==-1:
#         player_pos.y += 300 * dt
#     if xd==-1:
#         player_pos.x -= 300 * dt
#     if xd==1:
#         player_pos.x += 300 * dt
    
#     # flip() the display to put your work on screen
#     pygame.display.flip()

#     # limits FPS to 60
#     # dt is delta time in seconds since last frame, used for framerate independent physics.
#     dt = clock.tick(60) / 1000

if __name__ == "__main__":
    with GestureRecognizer.create_from_options(options) as recognizer:
        t0= time.perf_counter()*1000
        while True:
            # for event in pygame.event.get():
            #     if event.type == pygame.QUIT:
            #         pygame.quit()
            ret, frame = cap.read()
            if not ret:
                break
            cv2.imshow("cam", frame)
            if cv2.waitKey(1) & keyboard.is_pressed("esc"):
                break
            gestureRec(frame, t0)
            # display()
        cap.release()
        cv2.destroyAllWindows()
