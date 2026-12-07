"""
Forward kinematics of the xArm5 Lite using DH parameters.
Enter the joint angles J1-J5 (degrees) as shown in xArm Studio.
"""
import numpy as np

# DH parameters (mm, rad) - from the xArm5 Lite kinematics table
d     = [267, 0, 0, 0, 97]
a     = [0, 289.48866, 351.158796, 76, 0]
alpha = [-np.pi/2, 0, 0, -np.pi/2, 0]
offset = [0, -1.3849179, 2.7331843, -1.3482664, 0]   # T2, T3, T4 offsets


def dh(theta, d, a, alpha):
    """Transformation matrix from joint i to joint i+1 (Eq. 1)."""
    ct, st = np.cos(theta), np.sin(theta)
    ca, sa = np.cos(alpha), np.sin(alpha)
    return np.array([[ct, -st*ca,  st*sa, a*ct],
                     [st,  ct*ca, -ct*sa, a*st],
                     [0,      sa,     ca,    d],
                     [0,       0,      0,    1]])


def forward_kinematics(joints_deg):
    theta = np.radians(joints_deg) + np.array(offset)
    T = np.eye(4)
    for i in range(5):
        A = dh(theta[i], d[i], a[i], alpha[i])
        print(f"A{i+1} =\n{np.round(A, 3)}\n")
        T = T @ A
    return T


if __name__ == "__main__":
    joints = [float(input(f"J{i+1} (deg): ")) for i in range(5)]
    T = forward_kinematics(joints)
    print("Arm matrix  0T5 =\n", np.round(T, 3))
    px, py, pz = T[:3, 3]
    print(f"\nEnd-effector position: x = {px:.2f} mm, y = {py:.2f} mm, z = {pz:.2f} mm")
