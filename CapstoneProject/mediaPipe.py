import mediapipe as mp
import gameController
import cv2
import time
import keyboard
from threading import Thread

cap = cv2.VideoCapture(0)
g= gameController
BaseOptions = mp.tasks.BaseOptions
GestureRecognizer = mp.tasks.vision.GestureRecognizer
GestureRecognizerOptions = mp.tasks.vision.GestureRecognizerOptions
GestureRecognizerResult = mp.tasks.vision.GestureRecognizerResult
VisionRunningMode = mp.tasks.vision.RunningMode

def cOut(result=GestureRecognizerResult, output_image=mp.Image, timestamp_ms=int):
    gest=result.gestures
    if gest != []:
        gest = str(gest[0][0])
        b=gest.find('category_name=')+15
        e= len(gest)-2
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

options = GestureRecognizerOptions(
    base_options=BaseOptions(model_asset_path='C:/Users/Sebas/Documents/Visual Studio Code/CapstoneProject/gesture_recognizer.task'),
    running_mode=VisionRunningMode.LIVE_STREAM,
    result_callback=cOut)

def gestureRec(frame, t0):
    frame_timestamp_ms = int((time.perf_counter()*1000)-t0)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
    recognizer.recognize_async(mp_image, frame_timestamp_ms)


with GestureRecognizer.create_from_options(options) as recognizer:
    t0= time.perf_counter()*1000
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.imshow("Video", frame)
        if cv2.waitKey(1) & keyboard.is_pressed("esc"):
            break
        gestureRec(frame, t0)
        
    cap.release()
    cv2.destroyAllWindows()
