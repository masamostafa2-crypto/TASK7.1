import rclpy
from rclpy.node import Node
from turtlesim.msg import Color
#subscriber node

class colorNode(Node): #inheretanc
 def __init__(self):
    super().__init__('color_node') # take the function of initialization of the parent class
    self.subscription = self.create_subscription( Color, '/turtle1/color_sensor', self.color_callback, 10) # create a subscriber to subscribe to ultrasonic data
    self.timer1 = self.create_timer(1.0, self.color_callback) # after each 1 second , go and call the function beside it
 def color_callback(self, msg=None):
    if msg is None:
        return
    red = msg.r # value of red color
    blue = msg.b # value of blue color
    green = msg.g # value of green color
    colors = [red,green,blue]
    #determine the dominant color
    if max(colors) == red:
        self.get_logger().info(f"the dominant color is red")
        dom = 'red'
    elif max(colors) == green:
        self.get_logger().info(f"the dominant color is green")
        dom = 'green'
    elif max(colors) == blue:
        self.get_logger().info(f"the dominant color is blue")
        dom = 'blue'


    
def main():
    rclpy.init() # initialize the ROS2 communication
    node = colorNode() # create an object of the colorNode class
    rclpy.spin(node) # turn on the object
    node.destroy_node() # destroy the node when done
    rclpy.shutdown() 
if __name__ == '__main__':
    main()