# Experiment 1: Forward Kinematic Model of Robotic Manipulator

*Lab record: Exercise No. 1*

## Aim

Obtain the forward kinematic model for the manipulator xArm5 Lite.

## Theory

### Forward kinematics

Forward kinematics finds the position and orientation of the robot's end effector when all joint variables (θ or d) are known. In other words, it tells you where the end of the arm will be for given joint angles. It is used for robot motion planning, end-effector control, workspace analysis, and path and trajectory generation.

### Denavit–Hartenberg (DH) coordinate representation

The DH representation, introduced by Jacques Denavit and Richard S. Hartenberg, is a standard method to assign coordinate frames to the links of a robot, so that the transformation between adjacent links becomes simple. Coordinate frames are attached to the joints between two links.

**Steps in DH coordinate assignment**

1. **Identify all joints:** number the joints from 1 to n.
2. **Assign the Z-axis:** Zᵢ is the axis of rotation (revolute joint) or translation (prismatic joint).
3. **Assign the X-axis:** Xᵢ is perpendicular to Zᵢ and Zᵢ₋₁ and points along the common normal.
4. **Assign the Y-axis:** by the right-hand rule, Y = Z × X.
5. **Determine the DH parameters** aᵢ, αᵢ, dᵢ, θᵢ.

### DH parameters

| Parameter | Meaning | Revolute joint | Prismatic joint |
|-----------|---------|----------------|-----------------|
| aᵢ | Link length: distance between Zᵢ₋₁ and Zᵢ along Xᵢ | Constant | Constant |
| αᵢ | Link twist: angle between Zᵢ₋₁ and Zᵢ about Xᵢ | Constant | Constant |
| dᵢ | Joint offset: distance between Xᵢ₋₁ and Xᵢ along Zᵢ | Constant | Variable |
| θᵢ | Joint angle: angle between Xᵢ₋₁ and Xᵢ about Zᵢ | Variable | Constant |

### DH table of xArm5 Lite

| Joint | θ (rad) | d (mm) | α (rad) | a (mm) | Offset (rad) |
|-------|---------|--------|---------|--------|--------------|
| 1 | θ1 | 267 | −π/2 | 0 | 0 |
| 2 | θ2 | 0 | 0 | a2 = 289.48866 | T2_offset = −1.3849 |
| 3 | θ3 | 0 | 0 | a3 = 351.15879 | T3_offset = 2.7332 |
| 4 | θ4 | 0 | −π/2 | 76 | T4_offset = −1.3483 |
| 5 | θ5 | 97 | 0 | 0 | 0 |

`Tx_offset` is the offset joint angle from the mathematical zero position to the mechanical zero position of the robot:

```
T2_offset = -atan(284.5/53.5)                    = -1.3849179 rad (-79.35°)
T3_offset =  atan(284.5/53.5) + atan(342.5/77.5) =  2.7331843 rad (156.60°)
T4_offset = -atan(342.5/77.5)                    = -1.3482664 rad (-77.25°)
a2 = sqrt(284.5² + 53.5²) = 289.48866 mm
a3 = sqrt(77.5² + 342.5²) = 351.158796 mm
```

### Transformation matrix and arm matrix

Based on the DH convention, the transformation from joint *i* to joint *i+1* is

```
A(i) = Rot(z, θi) · Trans(z, di) · Trans(x, ai) · Rot(x, αi)

       | cosθi   -sinθi·cosαi    sinθi·sinαi    ai·cosθi |
     = | sinθi    cosθi·cosαi   -cosθi·sinαi    ai·sinθi |      ... (1)
       |   0         sinαi          cosαi           di    |
       |   0           0              0              1    |
```

For the 5-DOF robot, the arm matrix is

```
       | nx  ox  ax  px |
0T5 =  | ny  oy  ay  py |  =  A1 · A2 · A3 · A4 · A5
       | nz  oz  az  pz |
       | 0   0   0   1  |
```

The last column **[px py pz]ᵀ** gives the end-effector position.

**NB:** Add the offset to each joint variable before calculating the arm matrix.

| Joint variable (deg) | Joint variable (rad) | Offset (rad) | Joint variable + offset (rad) |
|----------------------|----------------------|--------------|-------------------------------|
| J1 = θ1 | θ1 | 0 | θ1 |
| J2 = θ2 | θ2 | −1.38 | θ2 − 1.38 |
| J3 = θ3 | θ3 | 2.73 | θ3 + 2.73 |
| J4 = θ4 | θ4 | −1.35 | θ4 − 1.35 |
| J5 = θ5 | θ5 | 0 | θ5 |

## Procedure

1. Find the DH parameters.
2. Open the Python code for the forward kinematics calculation: the Colab notebook **[Forward Kinematics – xArm5](https://colab.research.google.com/drive/1UxawQzu2dwd9k-PbHl7IA7Nt4ilQFLzI)** (use **File → Save a copy in Drive**), or [`fk.py`](fk.py) in this folder (`python3 fk.py`).
3. Input all DH values and calculate each transformation matrix A1–A5.
4. Calculate the arm matrix from the calculated matrices.
5. Display the result.
6. Turn on the xArm and open **xArm Studio**.
7. Adjust the sliders to set the joint values as in the calculation table.
8. Run the robot.
9. Observe the end-effector position of the real robot for the input joint values.
10. Compare the calculated value with the value observed on the real robot.

> ⚠️ Do not operate the robot in the absence of staff. Keep clear of moving parts.

## Calculation

Do the calculation for the three iterations below. For each, fill in the joint variable (rad) and joint variable + offset, then find A1–A5 and the arm matrix.

| Iteration | J1 (deg) | J2 (deg) | J3 (deg) | J4 (deg) | J5 (deg) |
|-----------|----------|----------|----------|----------|----------|
| 1 | 0 | 0 | 0 | 0 | 0 |
| 2 | 50 | −20 | 0 | 0 | 0 |
| 3 | 70 | 0 | −30 | 0 | 0 |

## Code

- Colab notebook: [Forward Kinematics – xArm5](https://colab.research.google.com/drive/1UxawQzu2dwd9k-PbHl7IA7Nt4ilQFLzI)
- [`fk.py`](fk.py): Python code to calculate the arm matrix. It asks for J1–J5 in degrees and prints A1–A5, the arm matrix and [px py pz].

## Observation

| Iteration | Calculated value (px, py, pz) mm | Observed value (X, Y, Z) mm |
|-----------|----------------------------------|-----------------------------|
| 1 | | |
| 2 | | |
| 3 | | |

## Result / Inference

The forward kinematic model of the xArm5 Lite was obtained using DH parameters. The end-effector position calculated from the arm matrix was compared with the position observed on the real robot.
