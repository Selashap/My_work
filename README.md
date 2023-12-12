this is the repositry for mobile robots PDE3432 assignment Made by Sela Shapira
this package called My_work, the latest program in this package is the one who works.
in order to copy the package to the robot please use the following command:
scp - r ros2_ws/src/My_work ubuntu@<the ip of the robot>:My_work
once you pulled the package and copied to the robot you should perform the following steps:
1) colcon build
2) source install/setup.bash
3) ros2 run My_work Robot_movement
