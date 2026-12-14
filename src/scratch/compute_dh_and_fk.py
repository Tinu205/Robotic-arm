import numpy as np 

def create_transformation_matrix(val):
    theta, d,  a, alpha = val
    matrix = np.array([
        [np.cos(theta),                 -np.sin(theta),                 0,              a],
        [np.cos(alpha)*np.sin(theta),   np.cos(alpha)*np.cos(theta),    -np.sin(alpha), -d*np.sin(alpha)],
        [np.sin(alpha)*np.sin(theta),   np.sin(alpha)*np.cos(theta),    np.cos(alpha),  d*np.cos(alpha)],
        [0,                             0,                              0,              1]
    ])
    return matrix

def matrix_multiplication(q1,q2,q3):
    yaw      = (q1,            0.22,   0,        0)
    shoulder = (q2-np.pi/2,    0,      0,       -np.pi/2)
    forearm  = (q3,            0,      0.9,     0)
    tool     = (0,             0,      0.4,     0)
    final_matrix = create_transformation_matrix(yaw) @ create_transformation_matrix (shoulder) @ create_transformation_matrix (forearm) @ create_transformation_matrix (tool)
    final_matrix = final_matrix @ np.array([
        [0,0,1,0],
        [1,0,0,0],
        [0,1,0,0],
        [0,0,0,1]
    ])
    return final_matrix

if __name__ == "__main__":
    final_matrix = matrix_multiplication(np.deg2rad(30),np.deg2rad(0),np.deg2rad(0))
    print(final_matrix)
    