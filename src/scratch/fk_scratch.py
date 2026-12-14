import numpy as np

def forward_kinematics(q1,q2,q3):
    # q1 = np.deg2rad(q1)
    # q2 = np.deg2rad(q2)
    # q3 = np.deg2rad(q3)
    matrix = np.array([
        [np.cos(q1)*np.cos(q2+q3),  -np.sin(q1),    np.cos(q1)*np.sin(q2+q3),   np.cos(q1)*((0.9*np.sin(q2))+(0.4*np.sin(q2+q3)))],
        [np.sin(q1)*np.cos(q2+q3),  +np.cos(q1),    np.sin(q1)*np.sin(q2+q3),   np.sin(q1)*((0.9*np.sin(q2))+(0.4*np.sin(q2+q3)))],
        [-np.sin(q2+q3),            0,              np.cos(q2+q3),              0.22+(0.9*np.cos(q2))+(0.4*(np.cos(q2+q3)))],
        [0,                         0,              0,                         1]
    ])
    rot_matrix = matrix[0:3,0:3]
    print(f"Rotation Matrix:\n{rot_matrix}")
    position = matrix[:3,3]
    print(f"Position:{position}")
    
forward_kinematics(np.deg2rad(30),np.deg2rad(0),np.deg2rad(0))