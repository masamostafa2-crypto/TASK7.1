import rclpy
from rclpy.node import Node

from turtlesim.msg import Color
from geometry_msgs.msg import Twist 
from std_msgs.msg import String
#publisher node

#
class turtle_publisher(Node): #inheretance 
    def __init__(self):
        super().__init__('turtle_publisher') # take the function of initialization of the parent class
        self.sub_velocity= self.create_subscription(Twist , '/turtle1/cmd_vel', self.vel_callback, 10) # create a publisher to publish twist data
        #createthe publish rate 
        #turns out that after using the keyboard m i HAVE to subscribe to cmd_vel in order to print the actuall speeds .
        #self.timer1 = self.create_timer(1.0, self.vel_callback) # after each 1 second , go and call the function beside it
        self.publisher_color = self.create_publisher(String , '/dominant_color', 10) # create a publisher to publish twist data
        #createthe publish rate 
        self.timer2 = self.create_timer(1.0, self.publish_dom) # after each 1 second , go and call the function beside it
        self.current_r = 0
        self.current_g = 0
        self.current_b = 0
        self.received_color = False
        self.subscription = self.create_subscription(Color, '/turtle1/color_sensor', self.color_callback, 10)
    def color_callback(self, msg):
        self.current_r = msg.r
        self.current_g = msg.g
        self.current_b = msg.b
        self.received_color = True
    def vel_callback(self, msg):
        self.get_logger().info(f"- Linear :  x:{msg.linear.x} - y: {msg.linear.y}, Angular z: {msg.angular.z}")
    """def publish_position(self): #used it when i was trying to publish the position of the turtle when i was using a hard code
        if not self.received_color:
            self.get_logger().info("Waiting for color data...")
            return
        msg= Twist() # create a message of type twist

        self.publisher_velocity.publish(msg) # publish the message
        self.get_logger().info(f'Publishing velocity - Linear: {msg.linear.x}, Angular: {msg.angular.z}')"""
    def publish_dom(self):
        #determine the dominant color agin in the publisher node
        colors = [self.current_r, self.current_g, self.current_b]
        if max(colors) == self.current_r:
            self.get_logger().info(f"the dominant color is red")
            dom = 'red'
        elif max(colors) == self.current_g:
            self.get_logger().info(f"the dominant color is green")
            dom = 'green'
        elif max(colors) == self.current_b:
            self.get_logger().info(f"the dominant color is blue")
            dom = 'blue'
        else:
            self.get_logger().info("No color data received yet.")
            return

      #i tried running the code , the color in the subscriber is correct , but it is wrong in the publisher
      # so i descoverd that the publisher itslef needs a subscribtion to acess the color topic first , then publish the dominante color m this is done by a color callback function

        string_msg = String()
        string_msg.data = dom
        
        self.publisher_color.publish(string_msg) 



def main ():
    rclpy.init() # initialize the ROS2 communication
    node = turtle_publisher() # create an object 
    rclpy.spin(node) # turn on the object
    node.destroy_node() # destroy the node when done
    rclpy.shutdown() # shutdown the ROS2 communication
if __name__ == '__main__':
    main()