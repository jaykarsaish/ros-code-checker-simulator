# Simulated pick-and-place ROS node
# Publishes commands to move arm to pick and place positions

import rospy
import time

rospy.init_node("good_node")

while not rospy.is_shutdown():
    rospy.loginfo("Node running safely")
    time.sleep(1)
