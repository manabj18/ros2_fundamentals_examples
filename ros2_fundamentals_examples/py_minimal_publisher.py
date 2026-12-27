#! /usr/bin/env python3

"""
description:this ros 2 node periodically publishes hello world messages to a topic.

----------
publishing topics:
this channel containing the hello world messages
/py_example_topic -std_msgs/string

subscription topics:
none

-----------
author:mana
date:dec-25,2026
"""
import rclpy #import the ros2 client library for python
from rclpy.node import Node#import the node class used for creating nodes

from std_msgs.msg import String


class MinimalPyPublisher(Node):
    """create a minimal publisher node.
    
    """
    def __init__(self):
        """
        create a custom node for publishing messages

        """
        #initialize the node with a name
        super().__init__('minimal_py_publisher')
        #create a publisher on the topic with a queue size of 10 messages
        self.publisher_1=self.create_publisher(String,'/py_example_topic',10)
        #create a timer with a period of 0.5 seconds to trigger publishing of message
        timer_period=0.5
        self.timer=self.create_timer(timer_period,self.timer_callback)
        #initialize a counter variable for message content
        self.i=0
    def timer_callback(self):
        """callback function executed periodically by the timer
        """
        #creste a new string message object
        msg=String()
        #set the message data with the counter
        msg.data='hello world: %d' %self.i
#publish the msg that u have created above to a topic
        self.publisher_1.publish(msg)
        #log a messsage indicating the message has been published 
        self.get_logger().info('Publishing:"%s" ' % msg.data)

        self.i=self.i+1
def main(args=None):
    """main function to start the ros2 node

    args(list ,optional):command line arguments.defaukt to none
    """
    rclpy.init(args=args)
    #create an instance of the minimal publisheer node
    minimal_py_publisher=MinimalPyPublisher()

    rclpy.spin(minimal_py_publisher)
    #destroy the node explicitly
    minimal_py_publisher.destroy_node()
    rclpy.shutdown()

if __name__ =='__main__' :
    main()