#!/usr/bin/env python3 

import rclpy 
from rclpy.node import Node 
from sensor_msgs.msg import JointState
from geometry_msgs.msg import PoseStamped
from scipy.spatial.transform import Rotation as R
from arm_kinematics import compute_dh_and_fk

import numpy as np

class FK_node(Node):
    def __init__(self):
        super().__init__('fk_node')
        self.subscription = self.create_subscription(JointState,'/joint_states',self.jointk_callback,10)
        self.publisher  =   self.create_publisher(PoseStamped,'fk_pose',10)
        
    def jointk_callback(self,msg):
        
        joint_dict = dict(zip(msg.name,msg.position))
        
        base_position = joint_dict['base_yaw_joint']
        shoulder_position = joint_dict['shoulder_joint']
        elbow_position = joint_dict['elbow_joint']
        
        matrix = self.create_matrix(base_position,shoulder_position,elbow_position)

        poses_msg = PoseStamped()
        poses_msg.header.stamp = msg.header.stamp
        poses_msg.header.frame_id = 'world'
        poses_msg.pose.position.x = float(matrix[0,3])
        poses_msg.pose.position.y = float(matrix[1,3])
        poses_msg.pose.position.z = float(matrix[2,3])
        
        quat = R.from_matrix(matrix[0:3,0:3]).as_quat()
        
        poses_msg.pose.orientation.x = quat[0] 
        poses_msg.pose.orientation.y = quat[1]
        poses_msg.pose.orientation.z = quat[2]
        poses_msg.pose.orientation.w = quat[3]
        
        self.publisher.publish(poses_msg)
        
    def create_matrix(self,bp,sp,ep):
        tool_matrix = compute_dh_and_fk.matrix_multiplication(bp,sp,ep)
        return tool_matrix


        
        
    
    
        

            
        
def main(args=None):
    rclpy.init(args=args)
    
    fk_node = FK_node()
    
    rclpy.spin(fk_node)
    
    fk_node.destroy_node()
    rclpy.shutdown()
    
if __name__ == '__main__':
    main()
        