import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

class robot_movement(Node):
	def __init__(self):
		super().__init__('robot_movement')
		self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
		self.LScan_sub = self.create_subscription(LaserScan, '/scan', self.Lidar_callback, 10)
	
	def Lidar_callback(self, msg):
		self.cmd_msg = Twist()
		rob_front_view =  msg.ranges[int(len(msg.ranges)//4)]
		rob_Left_view =  msg.ranges[int(len(msg.ranges))//8]
		rob_mid_Left_view =  msg.ranges[int(3*len(msg.ranges))//8]
		rob_right_view =  msg.ranges[int(len(msg.ranges)//2)]
# the front view of the robot is in the first quarter of the lidar range, therefore I devide the value by 4. and it relates to all sides (left, right)
		
		if rob_front_view > 0.5:
			self.cmd_msg.linear.x = 0.4
			self.cmd_msg.angular.z = 0.2
			self.cmd_pub.publish(self.cmd_msg)
		
		elif rob_right_view > 0.5:
			self.cmd_msg.linear.x = 0.4
			self.cmd_msg.angular.z = 0.3
			self.cmd_pub.publish(self.cmd_msg)
		
		elif rob_mid_Left_view > 0.5:
			self.cmd_msg.linear.x = 0.4
			self.cmd_msg.angular.z = 0.3
			self.cmd_pub.publish(self.cmd_msg)

		elif rob_Left_view > 0.5:
			self.cmd_msg.linear.x = 0.4
			self.cmd_msg.angular.z = 0.3
			self.cmd_pub.publish(self.cmd_msg)
		else:
			self.cmd_msg.linear.x = 0.0
			self.cmd_msg.angular.z = 0.5
			self.cmd_pub.publish(self.cmd_msg)

def main(args=None):
	rclpy.init(args=args)
	robot_movement_Node = robot_movement()
	rclpy.spin(robot_movement_Node)
	rclpy.shutdown()

if __name__ == "__main__":
	main()
