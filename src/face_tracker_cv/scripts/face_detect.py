#!/usr/bin/env python3
import cv2, rospy
from sensor_msgs.msg import Image
from geometry_msgs.msg import Point
from cv_bridge import CvBridge

bridge = CvBridge()
pub = rospy.Publisher("/face_detection/position", Point, queue_size=10)

# Use OpenCV cascade path (more reliable)

# Try OpenCV's default cascade path (some ROS builds lack cv2.data)
try:
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
except:
    cascade_path = "/usr/share/opencv4/haarcascades/haarcascade_frontalface_default.xml"

face_cascade = cv2.CascadeClassifier(cascade_path)

# Phone IP cam stream (DroidCam / IP Webcam)
cap = cv2.VideoCapture("http://172.20.120.218:4747/video", cv2.CAP_FFMPEG)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

rospy.init_node("face_detect")

rate = rospy.Rate(10)
while not rospy.is_shutdown():
    ret, img = cap.read()
    if not ret or img is None:
        print("No frame received")
        continue

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Better face detect settings
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    h, w = img.shape[:2]

    if len(faces) > 0:
        (x, y, wf, hf) = faces[0]

        # Draw face box
        cv2.rectangle(img, (x, y), (x+wf, y+hf), (0,255,0), 2)

        cx = x + wf/2
        cy = y + hf/2

        # normalize to (-1, 1)
        cxN = (cx - w/2) / (w/2)
        cyN = (cy - h/2) / (h/2)

        pub.publish(Point(cxN, cyN, 0))
        print(f"FACE: x={cxN:.2f}, y={cyN:.2f}")

    else:
        # No face -> stop robot
        pub.publish(Point(0, 0, 0))
        print("NO FACE")

    cv2.imshow("Phone Stream", img)
    cv2.waitKey(1)
    rate.sleep()

