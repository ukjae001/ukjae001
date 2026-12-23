# 강재욱 · Jae Wook Kang

Electrical and Computer Engineering · Seoul National University · [SHAPE](https://www.snu-shape.com/about) · [한국어](https://github.com/ukjae001/ukjae001/blob/main/README.ko.md)

I work on **humanoid control and robot perception**. At SHAPE, I train motion policies, run them on the Unitree G1’s onboard computer, and build tools to control the robot with everyday devices.

| SuperMimic · Whole-body tracking | SONIC · Dual-arm teleoperation prototype |
| :---: | :---: |
| ![A physical G1 stepping and turning while tracking a motion](https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-supermimic.webp) | ![A supported G1 following an operator’s arm movements](https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-teleop-masked.webp) |

## Unitree G1 · From Isaac Lab to onboard control

I fine-tuned **SuperMimic** in Isaac Lab, deployed it on a physical 29-DoF G1, and gave a short demonstration at the Humanoid AI Center opening ceremony.

- **Policy switching.** I built a finite-state machine to switch between SONIC, BeyondMimic, SuperMimic, and SuperSONIC.
- **Wireless operation.** I ran inference on the G1’s Jetson using ONNX Runtime. The kinematic planner ran on the GPU while the CPU handled the SONIC encoder and decoder and the SuperMimic policy.
- **Timing.** SuperMimic inference averaged **2.32 ms** on the Jetson. In a separate concurrent inference check before motor activation, all **2,199 cycles** met the 20 ms deadline.

[Policy switching and Python example](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md) · [MuJoCo & Docker setup](https://github.com/ukjae001/g1_sim2real)

## G1 AirPods · Smartphone and AirPods motion capture

How much of a person’s arm motion can we reconstruct from a few inertial sensors? Our team explored phone and AirPods inputs. I mapped phone motion to wrist targets and improved the inverse kinematics solver so the arm could move away from joint limits at a controlled speed.

In a **three-phone trial**, our team used IMUCoCo pose estimates and SONIC to control both arms of a supported G1 in real time. Continuous tracking lasted about **2 minutes 50 seconds**. We’re working on elbow ambiguity and tracking interruptions during gaps in the input stream.

**Manuscript submitted to KRoC 2027.**

[Wrist mapping and Python example](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md) · [Team paper and experiment logs](https://github.com/sesepark/smartphone-g1-teleop) · [Trial replay](https://sesepark.github.io/smartphone-g1-teleop/)

## Perception and robotics education

| Project | My contribution |
| :--- | :--- |
| **[Humanoid Challenge · Perception](https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final)** | Unified part-specific YOLO detectors in [one ROS 2 node](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444). Cached [3D points and RGB projections](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_2d_to_pcd_wrist/perception_2d_to_pcd_wrist/wrist_task_grasp_planner_node.py#L849-L914) from the wrist camera for reuse across grasp candidates in the same frame. |
| **[SO-101 Reinforcement Learning](https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md)** | Set up the robot arm learning environment and developed the RL lab materials. Students train a reaching policy with PPO and test it with domain randomization. |

## Research interests

How can a robot tell when an object starts to slip if its fingers block the camera’s view? I’m interested in combining RGB-D vision with tactile and thermal sensing for precise manipulation, and in stretchable electronics for sensing and displays.
