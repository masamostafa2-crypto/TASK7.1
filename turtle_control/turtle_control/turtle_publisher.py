import rclpy
from rclpy.node import Node
from turtle_subscriber import colorNode
from turtlesim.msg import Color
from geometry_msgs.msg import Twist 
#publisher node

#
class turtle_publisher(Node): #inheretance 
    def __init__(self):
        super().__init__('turtle_publisher') # take the function of initialization of the parent class
        self.publisher_ = self.create_publisher(Twist , '/turtle1/cmd_vel', 10) # create a publisher to publish twist data
        #createthe publish rate 
        self.timer = self.create_timer(1.0, self.publish_position) # after each 1 second , go and call the function beside it
         self.publisher_ = self.create_publisher(Color , '/dominant_color', 10) # create a publisher to publish twist data
        #createthe publish rate 
        self.timer = self.create_timer(1.0, self.publish_dom) # after each 1 second , go and call the function beside it
    def publish_postion(self):
        msg = Twist() # create a message of type twist
        msg.linear.x = 4.0 # set the linear x value of the message to the distance
        msg.angular.z = 4.0 # set the angular z value of the message to 0

        self.publisher_.publish(msg) # publish the message
        self.get_logger().info(f'Publishing velocity - Linear: {msg.linear.x}, Angular: {msg.angular.z}')
    def publish_dom(self):
        msg = Color() # create a message of type color
        msg.r = turtle_subscriber.red 
        msg.g = turtle_subscriber.green 
        msg.b = turtle_subscriber.blue
    
        colors = [msg.r,msg.g,msg.b]
        if max(colors) == msg.r:
            self.get_logger().info(f"the dominant color is red")
            dom = 'red'
        elif max(colors) == msg.g:
            self.get_logger().info(f"the dominant color is green")
            dom = 'green'
        elif max(colors) == msg.b:
            self.get_logger().info(f"the dominant color is blue")
            dom = 'blue'

        self.publisher_.publish(dom) # publish the message


def main ():
    rclpy.init() # initialize the ROS2 communication
    node = turtle_publisher() # create an object 
    rclpy.spin(node) # turn on the object
    node.destroy_node() # destroy the node when done
    rclpy.shutdown() # shutdown the ROS2 communication
if __name__ == '__main__':
    main()