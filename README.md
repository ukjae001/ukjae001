# 강재욱 · Jae Wook Kang

[SHAPE](https://www.snu-shape.com/about) · Seoul National University &nbsp; / &nbsp; [한국어](https://github.com/ukjae001/ukjae001/blob/main/README.ko.md)

I work on **RGB-D perception and robot control**. I use wrist cameras to locate parts for grasping and test how learned motions transfer from simulation to physical robots.

## Selected projects

| Project | My contribution |
| :--- | :--- |
| **[Humanoid Challenge · Perception](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/fcbca7b31a52884410d0d9b167d7ffa03786c6df)** | Unified part-specific YOLO detectors in [one ROS 2 node](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444). Cached [3D points and RGB projections](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_2d_to_pcd_wrist/perception_2d_to_pcd_wrist/wrist_task_grasp_planner_node.py#L849-L914) from the wrist camera for reuse across grasp candidates in the same frame. |
| **[G1 Sim2Real](https://github.com/ukjae001/g1_sim2real)** | Set up the [Docker and MuJoCo workflow](https://github.com/ukjae001/g1_sim2real/commit/ad846354cbbec2f2785ce39f30f80efac75559cc) for deploying reinforcement learning policies with ONNX Runtime on a 29-DoF humanoid. I also tested walking-to-motion transitions on a supported Unitree G1 using SONIC. |
| **[SO-101 Reinforcement Learning](https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md)** | Set up the robot arm learning environment and developed the RL lab materials. Students train a reaching policy with PPO and test it with domain randomization. |

## Motion tracking on the Unitree G1

**SONIC · SuperMimic**  
During a supported hardware trial, I saw the robot lose balance as it lowered its body. I proposed checking foot placement and recovery separately. In MuJoCo, one policy placed the foot more accurately but showed a larger torso orientation error after landing.

**G1 Airpots · Smartphone & AirPods motion capture**  
I worked on mapping phone motion to a wrist target and helping the arm recover from joint limits. In a team trial with a single iPhone, we saw gaps in wireless delivery even when the phone sampled regularly.

## Research interests

How can a robot tell that a grasp is secure after the fingers reach the target? I’m interested in combining vision with tactile and thermal sensing to study contact and grasp stability.

[**G1 Sequence Controller**](https://github.com/ukjae001/controller) &nbsp; · &nbsp; C++ state transitions and YAML motion sequences
