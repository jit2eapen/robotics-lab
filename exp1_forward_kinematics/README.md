# Exp 1: Forward Kinematics of the xArm5 Robot

## Aim

To compute the end-effector position of the **UFactory xArm5** (5-DOF) robot from a given set of joint angles using forward kinematics, and to verify the computed result on the real robot.

## Overview

| Part | Where | What you do |
|------|-------|-------------|
| A | Google Colab | Run the forward kinematics notebook for a set of joint angles and note the computed end-effector position |
| B | Real xArm5 | Move the robot to the same joint angles and read the actual end-effector position |
| C | Comparison | Compare computed vs. actual values and calculate the error |

---

## Part A: Forward Kinematics in Google Colab

**Notebook:** [Open in Colab](https://colab.research.google.com/drive/1UxawQzu2dwd9k-PbHl7IA7Nt4ilQFLzI)

1. Open the notebook link above (sign in with your Google account).
2. Click **File → Save a copy in Drive** so you work on your own copy.
3. Run all cells from the top (**Runtime → Run all**).
4. Enter the joint angles J1–J5 (in degrees) given by your instructor.
5. Note the computed end-effector position **(x, y, z)** in your observation table.

---

## Part B: Verification on the Real xArm5

> ⚠️ **Safety:** Work only under the supervision of the lab instructor. Keep the workspace clear and keep a hand near the **emergency stop** while the robot moves.

### Option 1: Using xArm Studio

1. Power on the xArm5 control box and connect to the robot from **xArm Studio** (enter the robot's IP address).
2. Enable the robot.
3. In the **Live Control** / joint control panel, set J1–J5 to the same angles used in Part A and move the robot.
4. Read the TCP position **(X, Y, Z)** shown in xArm Studio and note it in the table.

### Option 2: Using the xArm Python SDK

```bash
pip3 install xarm-python-sdk
```

```python
from xarm.wrapper import XArmAPI

arm = XArmAPI('192.168.1.xxx')   # replace with your robot's IP address
arm.motion_enable(enable=True)
arm.set_mode(0)
arm.set_state(0)

# Same joint angles as in Part A (degrees)
angles = [0, -30, -30, 60, 0]
arm.set_servo_angle(angle=angles, speed=20, wait=True)

code, pos = arm.get_position()   # [x, y, z, roll, pitch, yaw] in mm and degrees
print('Actual position (mm):', pos[:3])

arm.disconnect()
```

> The real robot reports position in **millimetres**. If your notebook gives metres, multiply by 1000 before comparing.

---

## Part C: Observation Table

| Trial | J1 | J2 | J3 | J4 | J5 | Computed x, y, z (Colab) | Actual X, Y, Z (robot) | Error |
|-------|----|----|----|----|----|--------------------------|------------------------|-------|
| 1 | | | | | | | | |
| 2 | | | | | | | | |
| 3 | | | | | | | | |

Error for each trial:

```
error = sqrt((X - x)^2 + (Y - y)^2 + (Z - z)^2)
```

## Result

The forward kinematics of the xArm5 robot was computed in Google Colab and verified on the real robot. The computed and actual end-effector positions were compared and the error was found to be ______ mm.
