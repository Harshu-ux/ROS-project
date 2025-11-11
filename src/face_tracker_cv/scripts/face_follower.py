#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist, Point

prev_ang = 0.0
prev_lin = 0.0
alpha = 0.6  # smoothing factor (0-1)

def callback(msg):
    global prev_ang, prev_lin
    vel = Twist()

    target_ang = -1.2 * msg.x
    target_lin = 0.25 * (1 - abs(msg.x)) if abs(msg.x) < 0.2 else 0.0

    vel.angular.z = alpha * prev_ang + (1 - alpha) * target_ang
    vel.linear.x  = alpha * prev_lin + (1 - alpha) * target_lin

    prev_ang, prev_lin = vel.angular.z, vel.linear.x
    pub.publish(vel)

rospy.init_node('face_follower')
pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
sub = rospy.Subscriber('/face_detection/position', Point, callback)
rospy.loginfo("Face follower node started...")
rospy.spin()

