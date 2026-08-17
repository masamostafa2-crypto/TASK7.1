from launch import LaunchDescription
from launch_ros.actions import Node
def generate_launch_description():
    turtle_subscriber = Node(
        package='turtle_control',
        executable='turtle_subscriber',
        name='turtle_subscriber'
  
    )
    turtle_publisher = Node(
        package='turtle_control',
        executable='turtle_publisher',
        name='turtle_publisher'
      
    )
    return LaunchDescription([turtle_subscriber, turtle_publisher])