import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

class robot_movement(Node)
	def __init__(self):
	super().__init__('robot_movement'):
	self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
	self.LScan_sub = self.create_subscriber(LaserScan, '/scan', Lidar_callback, 10)
	self.cmd_msg = Twist()
	
	def Lidar_callback(self, msg):
	# making an if loop for the avoiding condition
	if min(msg.range)< 1.0: # The lidar detects an object closer than 1 meter.
		self.cmd_msg.linear.x = 0.0
		self.cmd_msg.angular.x = 0.5
	else: # The lidar didn't detect an object.
		self.cmd_msg.linear.x = 0.5
		self.cmd_msg.angular.x = 0.0

	self.publisher.publish(self.cmd_msg)
	
def main(args=None):
	rclpy.init(args=args)
	Node = robot_movement()
	rclpy.spin(node)
	rclpy.shutdown()


if __name__ == "__main__":
	main()
