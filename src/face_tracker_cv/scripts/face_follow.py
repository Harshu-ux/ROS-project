#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist, Point

pub = rospy.Publisher("/cmd_vel", Twist, queue_size=10)
tw = Twist()

def callback(msg):
    x = msg.x   # horizontal error
    d = msg.y   # vertical error (distance proxy optional)

    # Tune these
    Kp_turn = 0.5
    Kp_forward = 0.2

    tw.angular.z = - Kp_turn * x     # turn to face person
    tw.linear.x  = Kp_forward * (0.5 - abs(x))  # move forward if centered

    if abs(x) < 0.1: tw.linear.x = 0.2
    if abs(x) > 0.4: tw.linear.x = 0 

    pub.publish(tw)

rospy.init_node("face_follow")
rospy.Subscriber("/face_detection/position", Point, callback)
rospy.spin()
