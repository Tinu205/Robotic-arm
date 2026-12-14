#!/usr/bin/env python3 

import rclpy 
from rclpy.node import Node 
from sensor_msgs.msg import JointState
from arm_kinematics import compute_dh_and_fk
import numpy as np

class Jointstate_subsciber(Node):
    def __init__(self):
        super().__init__('jointstate_subscriber')
        self.subscription = self.create_subscription(JointState,'/joint_states',self.listener_callback,10)
        
    def listener_callback(self,msg):
        
        joint_dict = dict(zip(msg.name,msg.position))
        
        base_position = joint_dict['base_yaw_joint']
        shoulder_position = joint_dict['shoulder_joint']
        elbow_position = joint_dict['elbow_joint']
        
        self.create_matrix(base_position,shoulder_position,elbow_position)
        
    def create_matrix(self,bp,sp,ep):
        tool_matrix = compute_dh_and_fk.matrix_multiplication(bp,sp,ep)
        print(tool_matrix)

    
    
        

            
        
def main(args=None):
    rclpy.init(args=args)
    
    js_subsciber = Jointstate_subsciber()
    
    rclpy.spin(js_subsciber)
    
    js_subsciber.destroy_node()
    rclpy.shutdown()
    
if __name__ == '__main__':
    main()
        