# 강재욱 · Jae Wook Kang

Electrical and Computer Engineering · Seoul National University · [SHAPE](https://www.snu-shape.com/about) · [한국어](https://github.com/ukjae001/ukjae001/blob/main/README.ko.md)

I work on getting learned motions to run on a real humanoid, the Unitree G1. My projects cover **motion tracking**, **teleoperation** and **3D perception** for grasping, and I teach robot learning at SHAPE, a student humanoid robotics club.

<table>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-supermimic.webp" width="260" alt="SuperMimic on a physical G1"></a><br><sub>SuperMimic on a physical G1</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md">General motion tracking · Unitree G1</a></strong><br>
One learned policy can follow many motions, but some need their own. I built the state machine that takes the G1 from <strong>SONIC</strong>, a general tracker, into a <strong>SuperMimic</strong> or BeyondMimic motion and back to walking. I also fine-tuned SuperMimic and ran it on the robot’s onboard computer.<br>
<strong>Finding:</strong> in simulation, a 57% smaller foot-placement error did not improve balance.<br>
<sub><a href="https://github.com/ukjae001/g1_sim2real">G1 Sim2Real</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md">Experiments &amp; my role</a></sub></td>
</tr>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-teleop-masked.webp" width="260" alt="SONIC dual-arm prototype"></a><br><sub>SONIC dual-arm prototype</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md">G1 AirPods · Smartphone teleoperation</a></strong><br>
Can everyday phones replace a motion-capture suit? I turned iPhone motion into wrist targets and fixed a solver failure that left the arm stuck at its joint limits. Our team then controlled both arms of a supported G1 with <strong>three phones</strong>.<br>
<strong>Output:</strong> co-authored paper submitted to KRoC 2027.<br>
<sub><a href="https://sesepark.github.io/smartphone-g1-teleop/">Trial replay</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#my-contribution">My role &amp; code</a> · <a href="https://github.com/sesepark/smartphone-g1-teleop">KRoC 2027 submission</a></sub></td>
</tr>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md"><img src="https://raw.githubusercontent.com/sesepark/ai-worker-humanoid-challenge/main/docs/images/competition-floor.jpg" width="260" alt="Competition floor · @sesepark"></a><br><sub>Competition floor · @sesepark</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md">Humanoid Challenge · RGB-D perception</a></strong><br>
The robot had to find and pick up small parts. I merged separate part detectors into <strong>one ROS 2 node</strong>, removed repeated 3D calculations from the grasp planner and traced low detection confidence to swapped color channels.<br>
<strong>Code:</strong> public in the team repository.<br>
<sub><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md#my-contribution">My role</a> · <a href="https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final">Perception code</a> · <a href="https://github.com/sesepark/ai-worker-humanoid-challenge">Team mission &amp; photos</a></sub></td>
</tr>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/so101-reach.gif" width="260" alt="Eight targets · 2× speed"></a><br><sub>Eight targets · 2× speed</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md">Teaching reinforcement learning · SO-101 arm</a></strong><br>
I wrote <strong>reinforcement learning lessons</strong> for new members of SHAPE, our student humanoid robotics club. Students train a robot arm in simulation, export the policy and learn why it can still miss on a real arm.<br>
<strong>Included:</strong> LeRobot deployment code and an example that runs without a robot.<br>
<sub><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md">Lab notes</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101/bridge.py">LeRobot code</a></sub></td>
</tr>
</table>

## Research

**[Hand-Held Smartphone Teleoperation of a G1 Humanoid Upper Body](https://github.com/sesepark/smartphone-g1-teleop/blob/main/paper/KRoC2027_handheld_smartphone_G1_teleoperation.pdf)**  
Sanghyun An, **Jae Wook Kang**, Sehwan Park · Submitted to KRoC 2027

**Does a more accurate step mean better balance?** I saw the real G1’s ankles give way as it lowered its body in a dance. In a MuJoCo test, rewarding accurate landings cut foot position error from **100.5 to 43.1 mm**, yet torso error after landing rose from **15.8° to 18.0°**. One training seed cannot settle the question, but it showed why I should [measure accuracy and recovery separately](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#does-a-more-accurate-step-mean-better-balance).

**Can the robot think fast enough?** I split planning and tracking across the Jetson GPU and CPU. With motor commands disabled, all **2,199 control cycles** met the **20 ms** deadline across three tests. When the robot kept falling in MuJoCo, I traced it to a lagging physics clock and [restored the loop to 200 Hz](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#why-did-the-robot-fall-only-in-simulation).

**What I want to study next.** How can a robot detect slip when its fingers block the camera’s view? I’m interested in combining RGB-D vision with tactile and thermal sensing for precise manipulation, and in stretchable electronics for sensing and displays.
