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
		rob_front_view =  msg.ranges[len(msg.ranges)/4] 
# the front view of the robot is in the first quarter of the lydar range, therefore i devide the value by 4.
		
		if rob_front_view > 1.0:
			self.cmd_msg.linear.x = 0.5
			self.cmd_msg.angular.z = 0.0
			self.cmd_pub.publish(self.cmd_msg)
		else:
			self.cmd_msg.linear.x = 0.0
			self.cmd_msg.angular.z = 0.5
			self.cmd_pub.publish(self.cmd_msg)
'''
class robot_movement(Node):
	def __init__(self):
		super().__init__('robot_movement')
		self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
		self.LScan_sub = self.create_subscription(LaserScan, '/scan', self.Lidar_callback, 10)
		
	def Lidar_callback(self, msg):
		self.cmd_msg = Twist()
		#self.cmd_msg.linear.x = 0.5
	# making an if loop for the avoiding condition
		if max(msg.ranges)< 1.0: # The lidar detects an object closer than 1 meter.
			self.cmd_msg.linear.x = 0.0
			self.cmd_msg.angular.x = 0.7
		else: 
			# The lidar didn't detect an object.
			self.cmd_msg.linear.x = 0.5
			self.cmd_msg.angular.x = 0.0
		
		self.cmd_pub.publish(self.cmd_msg)
		#print('hello')
		'''
def main(args=None):
	rclpy.init(args=args)
	robot_movement_Node = robot_movement()
	rclpy.spin(robot_movement_Node)
	rclpy.shutdown()

if __name__ == "__main__":
	main()
