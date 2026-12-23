# 강재욱 · Jae Wook Kang

Electrical and Computer Engineering · Seoul National University · [SHAPE](https://www.snu-shape.com/about) · [한국어](https://github.com/ukjae001/ukjae001/blob/main/README.ko.md)

I train and deploy **humanoid motion policies** on the Unitree G1 and build **3D perception** systems for robotic grasping.

<table>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-supermimic.webp" width="260" alt="SuperMimic on a physical G1"></a><br><sub>SuperMimic on a physical G1</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md">Unitree G1 · Whole-body control</a></strong><br>
I fine-tuned <strong>SuperMimic</strong> for a 29-DoF G1 and deployed it on the onboard Jetson for a live demo at the Humanoid AI Center opening. I built the state machine that switches from SONIC walking to SuperMimic or BeyondMimic and back.<br>
<sub><a href="https://github.com/ukjae001/g1_sim2real">G1 Sim2Real</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md">Timing tests &amp; Python</a></sub></td>
</tr>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-teleop-masked.webp" width="260" alt="SONIC dual-arm prototype"></a><br><sub>SONIC dual-arm prototype</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md">G1 AirPods · Smartphone teleoperation</a></strong><br>
I mapped iPhone motion to wrist targets with ARKit and limited joint speed near the arm’s range limits. In a separate trial, our team controlled both arms of a supported G1 with <strong>three phones</strong>.<br>
<sub><a href="https://sesepark.github.io/smartphone-g1-teleop/">Trial replay</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#python">Wrist mapping</a> · <a href="https://github.com/sesepark/smartphone-g1-teleop">KRoC 2027 submission</a></sub></td>
</tr>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md"><img src="https://raw.githubusercontent.com/sesepark/ai-worker-humanoid-challenge/main/docs/images/competition-floor.jpg" width="260" alt="Competition floor · @sesepark"></a><br><sub>Competition floor · @sesepark</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md">Humanoid Challenge · RGB-D perception</a></strong><br>
For a parts-sorting mission, I combined part-specific YOLO detectors into <strong>one ROS 2 node</strong>. I made the grasp planner reuse the wrist camera’s 3D projections across candidates in each frame.<br>
<sub><a href="https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final">Perception code</a> · <a href="https://github.com/sesepark/ai-worker-humanoid-challenge">Team mission &amp; photos</a></sub></td>
</tr>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/so101-reach.gif" width="260" alt="Eight targets · 2× speed"></a><br><sub>Eight targets · 2× speed</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md">SO-101 · Teaching robot learning</a></strong><br>
I wrote the <strong>SO-101 reinforcement learning lessons</strong>, implemented the LeRobot interface for a PPO policy trained in Isaac Lab and recorded the simulation demo.<br>
<sub><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md">Lab notes</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101/bridge.py">LeRobot code</a></sub></td>
</tr>
</table>

## Research

**[Hand-Held Smartphone Teleoperation of a G1 Humanoid Upper Body](https://github.com/sesepark/smartphone-g1-teleop/blob/main/paper/KRoC2027_handheld_smartphone_G1_teleoperation.pdf)**  
Sanghyun An, **Jae Wook Kang**, Sehwan Park · Submitted to KRoC 2027

**G1 control loop.** I split planning and tracking across the Jetson GPU and CPU. With motor commands disabled, all **2,199 control cycles** met the **20 ms** deadline across three tests. When the robot kept falling in MuJoCo, I traced it to a lagging physics clock and [restored the loop to 200 Hz](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#why-did-the-robot-fall-only-in-simulation).

How can a robot detect slip when its fingers block the camera’s view? I’m interested in combining RGB-D vision with tactile and thermal sensing for precise manipulation, and in stretchable electronics for sensing and displays.
