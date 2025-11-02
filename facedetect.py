import cv2
face_cascade=cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
webcam=cv2.VideoCapture(0)
while True:
    ret,frame=webcam.read()
    if not ret:
        break
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    faces=face_cascade.detectMultiScale(gray,1.5,3)
    for (x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),3)
        cv2.putText(frame,'Danica',(x,y-10),cv2.FONT_HERSHEY_COMPLEX,1,(0,255,255),2)
        
    cv2.imshow("Face detection", frame)

   
    key = cv2.waitKeyEx(10)
    if key == ord('q'):
        break
webcam.release()
cv2.destroyAllWindows()