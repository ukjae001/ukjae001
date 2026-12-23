# 강재욱 · Jae Wook Kang

**Robotics & Computer Vision** · SHAPE, Seoul National University

I work on how robots turn camera observations into motion. My projects span wrist-mounted RGB-D cameras for grasp planning and whole-body motion tracking on the Unitree G1.

## How do we know a motion succeeded?

While testing a dance sequence on a supported G1, I noticed the robot losing balance as it lowered its body. I proposed measuring foot placement and balance recovery separately. In simulation, a controller that placed the foot more accurately still showed a larger torso orientation error after landing.

That distinction also shapes my interest in manipulation. Once a gripper reaches the target, what can tactile feedback tell us about whether the object is secure?

## Selected work

| Project | What I worked on |
|---|---|
| [ROS 2 part detection](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444) | Consolidated part-specific YOLO detectors into one configurable ROS 2 node. Each detection carries its source camera, mask and center point. |
| [Wrist RGB-D perception](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/fcbca7b31a52884410d0d9b167d7ffa03786c6df) | Cached 3D points and their image projections so grasp candidates could share computations within a frame. Added a tool to replay images on ROS 2 topics. |
| [G1 Sim2Real](https://github.com/ukjae001/g1_sim2real) | Documented the MuJoCo and hardware deployment workflow, configured graphics in Docker and updated how the C++ keyboard input thread shuts down. |
| [G1 Sequence Controller](https://github.com/ukjae001/controller) | Implemented timed C++ states for standing, squatting and waving, with motion sequences defined in YAML. |

**Tools** · Python · C++ · ROS 2 · MuJoCo · ONNX Runtime · Docker
