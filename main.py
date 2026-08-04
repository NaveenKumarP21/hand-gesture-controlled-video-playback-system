"""
Hand Gesture Controlled Video Playback System

Author: Naveen Kumar P

Description:
AI-powered computer vision application that enables users to control
video playback and system volume using real-time hand gestures.
"""

import cv2
import mediapipe as mp
import numpy as np
import math
import pyautogui
import time
import win32gui
import win32con

from pycaw.pycaw import AudioUtilities


# ---------------- AUDIO SETUP ----------------

devices = AudioUtilities.GetSpeakers()

volume = devices.EndpointVolume

minVol, maxVol = volume.GetVolumeRange()[:2]


# ---------------- MEDIAPIPE SETUP ----------------

mpHands = mp.solutions.hands

hands = mpHands.Hands(
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mpDraw = mp.solutions.drawing_utils


# ---------------- CAMERA SETUP ----------------

cap = cv2.VideoCapture(0)

window_name = "Gesture Controlled Media Player"

cv2.namedWindow(
    window_name,
    cv2.WINDOW_NORMAL
)

cv2.resizeWindow(
    window_name,
    450,
    350
)


# ---------------- VARIABLES ----------------

paused = False

lastGestureTime = 0
cooldown = 1

statusText = "PLAYING"
statusColor = (0,255,0)

gestureText = "None"

volumeText = ""
volumeTime = 0

previousVolume = 0

prevTime = time.time()



# ---------------- FINGER COUNT ----------------

def count_fingers(hand):

    count = 0

    tips = [8,12,16,20]

    for tip in tips:
        if hand.landmark[tip].y < hand.landmark[tip-2].y:
            count += 1


    # Thumb

    if hand.landmark[4].x < hand.landmark[3].x:
        count += 1

    return count



# ---------------- MAIN LOOP ----------------

while True:

    success, frame = cap.read()

    if not success:
        break


    frame = cv2.flip(frame,1)

    rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )


    results = hands.process(rgb)

    h,w,_ = frame.shape

    currentTime = time.time()



    # -------- HAND DETECTION --------

    if results.multi_hand_landmarks and results.multi_handedness:


        for idx, hand in enumerate(results.multi_hand_landmarks):

            label = results.multi_handedness[idx].classification[0].label


            mpDraw.draw_landmarks(
                frame,
                hand,
                mpHands.HAND_CONNECTIONS
            )


            # -------- RIGHT HAND PLAY PAUSE --------


            if label == "Right":

                fingers = count_fingers(hand)


                if currentTime - lastGestureTime > cooldown:


                    # FIST PAUSE

                    if fingers == 0 and not paused:

                        pyautogui.press("space")

                        paused = True

                        statusText = "PAUSED"
                        statusColor = (0,0,255)

                        gestureText = "FIST - PAUSE"

                        lastGestureTime = currentTime



                    # OPEN PALM PLAY

                    elif fingers == 5 and paused:

                        pyautogui.press("space")

                        paused = False

                        statusText = "PLAYING"
                        statusColor = (0,255,0)

                        gestureText = "PALM - PLAY"

                        lastGestureTime = currentTime



            # -------- LEFT HAND VOLUME --------


            else:

                x1 = int(hand.landmark[4].x*w)
                y1 = int(hand.landmark[4].y*h)

                x2 = int(hand.landmark[8].x*w)
                y2 = int(hand.landmark[8].y*h)


                distance = math.hypot(
                    x2-x1,
                    y2-y1
                )


                distance = np.clip(
                    distance,
                    20,
                    200
                )


                volumeLevel = np.interp(
                    distance,
                    [20,200],
                    [minVol,maxVol]
                )


                volume.SetMasterVolumeLevel(
                    volumeLevel,
                    None
                )


                volumePercent = np.interp(
                    distance,
                    [20,200],
                    [0,100]
                )



                if abs(volumePercent-previousVolume) > 2:

                    volumeText = f"Volume : {int(volumePercent)}%"

                    volumeTime = time.time()



                previousVolume = (
                    previousVolume*0.8 +
                    volumePercent*0.2
                )



                cv2.circle(
                    frame,
                    (x1,y1),
                    10,
                    (255,0,255),
                    -1
                )


                cv2.circle(
                    frame,
                    (x2,y2),
                    10,
                    (255,0,255),
                    -1
                )


                cv2.line(
                    frame,
                    (x1,y1),
                    (x2,y2),
                    (255,0,255),
                    3
                )



    # -------- UI --------


    cv2.rectangle(
        frame,
        (10,10),
        (270,85),
        (0,0,0),
        -1
    )


    cv2.putText(
        frame,
        f"Status : {statusText}",
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        statusColor,
        2
    )


    cv2.putText(
        frame,
        f"Gesture : {gestureText}",
        (20,70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255,255,0),
        2
    )



    # -------- VOLUME DISPLAY --------


    if time.time()-volumeTime < 1.5:


        cv2.rectangle(
            frame,
            (w-230,h-65),
            (w-20,h-20),
            (0,0,0),
            -1
        )


        cv2.putText(
            frame,
            volumeText,
            (w-215,h-35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (0,255,255),
            2
        )



    # -------- FPS --------


    fps = 1/(time.time()-prevTime)

    prevTime = time.time()


    cv2.putText(
        frame,
        f"FPS : {int(fps)}",
        (w-110,35),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0,255,255),
        2
    )



    # -------- WINDOW --------


    cv2.imshow(
        window_name,
        frame
    )



    hwnd = win32gui.FindWindow(
        None,
        window_name
    )


    if hwnd:

        win32gui.SetWindowPos(
            hwnd,
            win32con.HWND_TOPMOST,
            0,
            0,
            0,
            0,
            win32con.SWP_NOMOVE |
            win32con.SWP_NOSIZE
        )



    key = cv2.waitKey(1)


    if key == 27:
        break



# -------- RELEASE --------

cap.release()
cv2.destroyAllWindows()