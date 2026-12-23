# 강재욱 · Jae Wook Kang

Electrical and Computer Engineering · Seoul National University · [SHAPE](https://www.snu-shape.com/about) · [한국어](https://github.com/ukjae001/ukjae001/blob/main/README.ko.md)

I work on **3D perception and robot learning**. At SHAPE, I turn wrist-camera images into 3D points for grasping and test learned motion policies on a physical Unitree G1.

| Selected projects | My contribution |
| :--- | :--- |
| **[Humanoid Challenge · Perception](https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md)** | Unified part-specific YOLO detectors in [one ROS 2 node](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444). Made the grasp planner reuse [RGB-D projections](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_2d_to_pcd_wrist/perception_2d_to_pcd_wrist/wrist_task_grasp_planner_node.py#L849-L914) across candidates in the same frame. |
| **[G1 Sim2Real](https://github.com/ukjae001/g1_sim2real)** | Set up the [Docker and MuJoCo workflow](https://github.com/ukjae001/g1_sim2real/commit/ad846354cbbec2f2785ce39f30f80efac75559cc) for testing learned policies. Implemented [policy switching](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md) for walking, whole-body motion and the return to walking. |
| **[SO-101 Reinforcement Learning](https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md)** | Set up the robot arm lab and wrote the RL exercises. Students train a reaching policy with PPO and test it under domain randomization. |

## On the robot

| [SuperMimic · Whole-body tracking](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md) | [SONIC · Dual-arm teleoperation](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md) |
| :---: | :---: |
| ![A physical G1 stepping and turning while tracking a motion](https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-supermimic.webp) | ![A supported G1 following an operator’s arm movements](https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-teleop-masked.webp) |

### Unitree G1 · From simulation to a live demonstration

I fine-tuned **SuperMimic** for a 29-DoF G1, deployed it on the robot’s Jetson and demonstrated it at the Humanoid AI Center opening ceremony.

- **Onboard inference.** I ran the motion planner on the GPU and the tracking policies on the CPU. In a preflight test with motor commands disabled, **all 2,199 control ticks met the 20 ms deadline**.
- **Balance after landing.** In a MuJoCo comparison, the policy that placed the foot closer to its target also produced a larger torso angle error after landing. That led me to evaluate foot placement and balance recovery separately. [Experiment notes and Python example](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md)

### G1 AirPods · Can three phones drive both arms?

I mapped iPhone motion to a robot wrist target using ARKit. I also modified the inverse kinematics solver to control how fast the arm moves away from a joint limit. [Wrist mapping example](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#python)

In a separate team experiment, we used **three smartphone IMUs**, IMUCoCo and SONIC to drive both arms of a gantry-supported G1. The final run lasted about **2 min 50 s**. [Replay the estimated poses and targets](https://sesepark.github.io/smartphone-g1-teleop/) · [Experiment logs](https://github.com/sesepark/smartphone-g1-teleop)

**[Hand-Held Smartphone Teleoperation of a G1 Humanoid Upper Body](https://github.com/sesepark/smartphone-g1-teleop/blob/main/paper/KRoC2027_handheld_smartphone_G1_teleoperation.pdf)**  
Sanghyun An, **Jae Wook Kang**, Sehwan Park · Submitted to KRoC 2027

## Research interests

How can a robot detect slip when its fingers block the camera’s view? I’m interested in combining RGB-D vision with tactile and thermal sensing for precise manipulation, and in stretchable electronics for sensing and displays.
