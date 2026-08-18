ROS 2 Turtlesim Teleop & Dominant Color Analyzer

A ROS 2 package written in Python (`rclpy`) that interacts with the standard `turtlesim` simulation. It listens to keyboard teleoperation velocity commands, monitors the background color beneath the turtle, determines which RGB channel is dominant, and publishes that color as a text string.

##  Features
* **Velocity Tracking:** Captures and logs real-time `geometry_msgs/msg/Twist` keyboard commands.
* **Color Analysis:** Subscribes to the turtle's color sensor feed (`turtlesim/msg/Color`).
* **Dynamic String Publishing:** Determines the highest RGB values (Red, Green, or Blue) and publishes the result to a dedicated `/dominant_color` topic.

---

##  Project Structure
Your workspace should contain these two primary nodes:

1. **`turtle_publisher`**: The core node. It handles tracking velocity inputs, checking colors, and publishing the dominant color name string.
2. **`color_node`**: A dedicated subscriber node that prints out independent color evaluation logs directly to the console.

---

## How to Run the Project

Follow these steps in separate terminal tabs to run the entire system. Don't forget to source your ROS 2 environment in every new terminal (`source /opt/ros/$ROS_DISTRO/setup.bash`).

### Step 1: Start the Turtlesim Simulator
Launch the visual simulation environment:
```bash
ros2 run turtlesim turtlesim_node
```

### Step 2: Run the Turtle Publisher Node
Run your main controller and publisher script:
```bash
python3 turtle_publisher.py
```

### Step 3: Run the Color Subscriber Node
Run your secondary checking node to see the console tracking metrics:
```bash
python3 color_node.py
```

### Step 4: Drive the Turtle (Keyboard Teleop)

While i was testing with the official `turtlesim` teleop node (`turtle_teleop_key`) revealed a bug where the angular movements failed to trigger the subscriber/publisher properly. 

To resolve this issue, i used the generic ros2 keyboard teleop **`teleop_twist_keyboard`** package. This tool ensures that all raw twist messages (both linear and angular) trigger callbacks perfectly, making it fully compatible with the system architecture.

#### 1. Install the Generic Keyboard Package
If you do not have it installed, run the installation command for your specific ROS 2 distribution:
```bash
sudo apt install ros-\$ROS_DISTRO-teleop-twist-keyboard
```

#### 2. Run with Turtlesim (Remapping the Topic)
By default, the generic package publishes directly to `/cmd_vel`. Because the simulator listens on a namespace, you **must** remap the topic on launch so your node can capture the angular and linear values:
```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r cmd_vel:=/turtle1/cmd_vel
```

---

## Verifying the Topics

You can verify that everything is working properly and inspect live data flowing across the network using the following ROS 2 CLI tools.

* **List all active topics:**
  ```bash
  ros2 topic list
  ```

* **Echo the dominant color string:**
  ```bash
  ros2 topic echo /dominant_color
  ```

* **Check the topic data structure types:**
  ```bash
  ros2 topic info /dominant_color
  ```
#### Internal Subscriber Design Choice
* **Self-Contained Data Pipeline:** The `turtle_publisher` node does not just blindly send out data; it contains an internal subscriber to `/turtle1/color_sensor`. During development, it was discovered that the publisher cannot accurately calculate the current dominant color in a vacuum. It must actively listen to and capture the live background color stream from the simulation environment *first*. 
* **Callback:** The node uses its `color_callback` function to constantly update internal state variables (`self.current_r`, `self.current_g`, `self.current_b`). This ensures that whenever the 1-second publishing timer triggers, the node always calculates the dominant color using the freshest, real-time data frame available.

  ##  Features & Architecture

This package leverages a modular ROS 2 architecture to combine motion monitoring with color sensor feedback. 

###  Node Breakdown

#### 1. Turtle Publisher Node (`turtle_publisher`)
The primary coordinator node handling concurrent asynchronous tasks using ROS 2 timers and callback queues:
* **Motion Telemetry Logging:** Subscribes to `/turtle1/cmd_vel` to capture raw `geometry_msgs/msg/Twist` inputs. Translates and logs continuous execution speeds (linear x, y and angular z) straight to the terminal.
* **Asynchronous State Tracking:** Intercepts environmental matrix data from `/turtle1/color_sensor` to continuously cache real-time RGB values without blocking primary processing threads.
* **String Parsing Logic:** Every 1.0 seconds, an internal timer triggers a comparison matrix. It extracts the raw peaks from the sensor cache, determines the dominant vector, and wraps it into a standard `std_msgs/msg/String` payload.
* **Topic Decoupling:** Isolates internal evaluation feedback from the simulation, broadcasting the refined result to a public `/dominant_color` ecosystem topic.

#### 2. Color Observer Node (`color_node`)
A dedicated, isolated diagnostic node used for verifying telemetry streams:
* **Independent Auditing:** Subscribes cleanly to `/turtle1/color_sensor` to parse raw data streams completely independent of the main controller node.
* **Safe Trapping & Validation:** Built with strict boundary checks (`if msg is None`) to insulate your runtime environment from breaking when handling intermittent or uninitialized simulation frames.

### 📊 Network Data Flow Matrix
The diagram below illustrates how your nodes communicate seamlessly across the ROS 2 graph:

```text
[turtle_teleop_key]  ---> (/turtle1/cmd_vel)       ---> [turtle_publisher]
[turtlesim_node]     ---> (/turtle1/color_sensor)  ---> [turtle_publisher] & [color_node]
[turtle_publisher]   ---> (/dominant_color)        ---> (Public Network Stream)
```

