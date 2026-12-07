# Experiment 1: DH Parameters and Forward Kinematics of xArm5 Lite

## Objective

Obtain the DH parameters of the xArm5 Lite and find its forward kinematics. Verify the calculated end-effector position on the real robot.

## Theory

### DH parameter table

| Joint | θ (rad) | d (mm) | α (rad) | a (mm) | Offset (rad) |
|-------|---------|--------|---------|--------|--------------|
| 1 | θ1 | 267 | −π/2 | 0 | 0 |
| 2 | θ2 | 0 | 0 | a2 = 289.48866 | T2_offset = −1.3849 |
| 3 | θ3 | 0 | 0 | a3 = 351.158796 | T3_offset = 2.7332 |
| 4 | θ4 | 0 | −π/2 | 76 | T4_offset = −1.3483 |
| 5 | θ5 | 97 | 0 | 0 | 0 |

**Note:** `Tx_offset` is the offset joint angle from the mathematical zero position to the mechanical zero position of the robot.

```
T2_offset = -atan(284.5/53.5)                    = -1.3849179 rad (-79.35°)
T3_offset =  atan(284.5/53.5) + atan(342.5/77.5) =  2.7331843 rad (156.60°)
T4_offset = -atan(342.5/77.5)                    = -1.3482664 rad (-77.25°)
a2 = sqrt(284.5² + 53.5²) = 289.48866 mm
a3 = sqrt(77.5² + 342.5²) = 351.158796 mm
```

### Transformation matrix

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

**Part A: Calculation (Google Colab)**

1. Find the DH parameters (table above).
2. Open the Colab notebook: **[Forward Kinematics – xArm5](https://colab.research.google.com/drive/1UxawQzu2dwd9k-PbHl7IA7Nt4ilQFLzI)**. Use **File → Save a copy in Drive**.
3. Enter the DH values and joint angles J1–J5, and calculate each transformation matrix A1–A5.
4. Calculate the arm matrix 0T5 = A1·A2·A3·A4·A5.
5. Note the end-effector position [px py pz] from the result.

The same calculation is also given as a Python script, [`fk.py`](fk.py):

```bash
python3 fk.py
```

**Part B: Verification on the real robot**

6. Turn on the xArm and open **xArm Studio**.
7. Adjust the sliders to set the joint angles J1–J5 as in the calculation table.
8. Run the robot.
9. Observe the end-effector position (X, Y, Z) of the real robot shown in xArm Studio.
10. Compare the calculated value with the value observed on the real robot.

> ⚠️ Work only under the supervision of the lab instructor. Keep the workspace clear and a hand near the emergency stop.

**Check:** with all joints at 0°, the calculation gives **x = 207, y = 0, z = 112 mm**, which is the xArm5 home position.

## Calculation

| Joint variable (deg) | Joint variable (rad) | Offset (rad) | Joint variable + offset (rad) |
|----------------------|----------------------|--------------|-------------------------------|
| J1 = | | 0 | |
| J2 = | | −1.38 | |
| J3 = | | 2.73 | |
| J4 = | | −1.35 | |
| J5 = | | 0 | |

A1 = &nbsp;&nbsp;&nbsp; A2 = &nbsp;&nbsp;&nbsp; A3 = &nbsp;&nbsp;&nbsp; A4 = &nbsp;&nbsp;&nbsp; A5 =

0T5 =

## Observation

| Trial | J1 | J2 | J3 | J4 | J5 | Calculated (px, py, pz) mm | Observed (X, Y, Z) mm |
|-------|----|----|----|----|----|----------------------------|-----------------------|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |

## Result

The DH parameters of the xArm5 Lite were obtained and the forward kinematics was calculated. The calculated end-effector position was compared with the position observed on the real robot.
