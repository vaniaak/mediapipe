import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands.Hands(max_num_hands=1)

cap = cv2.VideoCapture(0)

while True:
    sucsess, frame = cap.read()

    if not sucsess:
        break

    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = mp_hands.process(frameRGB)

    status = "not ok"

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            landmark = hand.landmark
            
            
            if landmark[4].x > landmark[3].x: 
                thumb_open = True
            else:
                thumb_open = False

           
            other_fingers_open = 0
            for tip in [8, 12, 16, 20]:
                if landmark[tip].y < landmark[tip - 2].y:
                    other_fingers_open += 1
            
            
            if thumb_open and other_fingers_open == 4:
                status = "not ok"
            else:
                status = "ok"
            break

    cv2.putText(frame, status, (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 255, 0), 3)

    cv2.imshow('WebCame', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()