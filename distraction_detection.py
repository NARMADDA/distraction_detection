import cv2
import mediapipe as mp
font=cv2.FONT_HERSHEY_SIMPLEX
org=(50,50)
fontScale=1
color=(255,0,0)
thickness=2
hand_detect=mp.solutions.face_mesh.FaceMesh()
draw_utlts=mp.solutions.drawing_utils
cap=cv2.VideoCapture(0)
while True:
    _,frame=cap.read()
    rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    output=hand_detect.process(rgb)
    hands=output.multi_face_landmarks
    f_h,f_w,c=frame.shape
    l=[]
    if hands:
        for hand in hands:
            draw_utlts.draw_landmarks(frame,hand)
            landmarks=hand.landmark
            for id, landmark in enumerate(landmarks):
                x = int(landmark.x * f_w)
                y = int(landmark.y * f_h)
                l.append([id,x,y])
                #print(l)
    if len(l)!=0:
        if l[137][1] < l[93][1]:
            cv2.putText(frame, "Distracted",org,font,fontScale, color, thickness)
        elif l[323][1] < l[376][1]:
            cv2.putText(frame, "Distracted",org,font,fontScale, color, thickness)
        else:
            cv2.putText(frame, "Focused",org,font,fontScale, color, thickness)
    cv2.imshow('fam1',frame)
    cv2.waitKey(1)