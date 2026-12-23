# 강재욱 · Jae Wook Kang

Electrical and Computer Engineering · Seoul National University · [SHAPE](https://www.snu-shape.com/about) · [한국어](https://github.com/ukjae001/ukjae001/blob/main/README.ko.md)

I work on getting learned motions to run on a real humanoid, the Unitree G1. My projects cover **motion tracking**, **teleoperation** and **3D perception** for grasping, and I teach reinforcement learning at SHAPE, a student humanoid robotics club.

### <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md">General motion tracking · Unitree G1</a>

<a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-supermimic.webp" align="left" width="32%" alt="SuperMimic on a physical G1"></a>

One learned policy can follow many motions, but the hardest ones need a policy of their own. I built the state machine that takes the G1 from <strong>SONIC</strong>, a general tracker, into a motion-specific policy (<strong>SuperMimic</strong> or BeyondMimic) and back to walking. I also fine-tuned SuperMimic and ran a dance on a gantry-supported G1, using only the robot’s onboard computer.

<strong>Early result:</strong> in simulation with one training seed, a 57% smaller foot-placement error did not improve balance.

<sub><a href="https://github.com/ukjae001/g1_sim2real">Earlier sim-to-real workspace</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md">Experiments &amp; my role</a></sub>

<br clear="all">

### <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md">G1 AirPods · Smartphone teleoperation</a>

<a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-teleop-masked.webp" align="left" width="32%" alt="SONIC dual-arm prototype"></a>

How far can everyday phones go in place of a motion-capture suit? In a one-arm prototype, I turned iPhone position into wrist targets. I also fixed a solver failure that left the arm stuck at its joint limits. That fix was active when our team controlled both arms of a gantry-supported G1 with <strong>three phones</strong>.

<strong>Output:</strong> co-authored paper submitted to KRoC 2027.

<sub><a href="https://sesepark.github.io/smartphone-g1-teleop/">Trial replay</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#my-contribution">My role &amp; code</a> · <a href="https://github.com/sesepark/smartphone-g1-teleop">KRoC 2027 submission</a></sub>

<br clear="all">

### <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md">Humanoid Challenge · RGB-D perception</a>

<a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md"><img src="https://raw.githubusercontent.com/sesepark/ai-worker-humanoid-challenge/main/docs/images/competition-floor.jpg" align="left" width="32%" alt="Competition floor · @sesepark"></a>

The robot had to find and pick up small parts. I merged separate part detectors into <strong>one ROS 2 node</strong>, cut repeated calculations in the 3D grasp code and traced low detection confidence to swapped color channels.

<strong>Code:</strong> public in the team repository.

<sub><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md#my-contribution">My role</a> · <a href="https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final">Perception code</a> · <a href="https://github.com/sesepark/ai-worker-humanoid-challenge">Team mission &amp; photos</a> · Photo: @sesepark</sub>

<br clear="all">

### <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md">Teaching reinforcement learning · SO-101 arm</a>

<a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/so101-reach.webp" align="left" width="32%" alt="Eight targets · 2× speed"></a>

I wrote <strong>reinforcement learning lessons</strong> for new members of SHAPE, our student humanoid robotics club. Students train a robot arm in simulation, export the policy and learn why it can still miss on a real arm.

<strong>Included:</strong> an excerpt of the LeRobot deployment code, with an example that runs without a robot.

<sub><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md">Course outline</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101/bridge.py">LeRobot code</a></sub>

<br clear="all">

## Research

**[Hand-Held Smartphone Teleoperation of a G1 Humanoid Upper Body](https://github.com/sesepark/smartphone-g1-teleop/blob/main/paper/KRoC2027_handheld_smartphone_G1_teleoperation.pdf)**  
Sanghyun An, **Jae Wook Kang**, Sehwan Park · Submitted to the Korea Robotics Society Annual Conference (KRoC) 2027

**Does a more accurate step mean better balance?** I saw the real G1’s ankles give way as it lowered its body in a dance. I proposed scoring foot accuracy and recovery separately. In our test in the MuJoCo physics simulator, rewarding accurate landings cut foot position error from **100.5 to 43.1 mm**, yet torso error after landing rose from **15.8° to 18.0°**. One training seed cannot settle the question, but it shows [why both need measuring](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#does-a-more-accurate-step-mean-better-balance).

**Can the robot think fast enough?** I split planning and tracking across the GPU and CPU of the robot’s onboard Jetson computer. With motor commands disabled, all **2,199 control cycles** met the **20 ms** deadline in three short tests, and a separate 30-minute run missed 1 of 90,251. When the robot kept falling in MuJoCo, I traced it to a physics clock that slowed down and paused, and [fixed four causes of delay](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#why-did-the-robot-keep-falling-in-mujoco).

**What I want to study next.** How can a robot detect slip when its fingers block the camera’s view? I’m interested in combining RGB-D vision with tactile and thermal sensing for precise manipulation, and in stretchable electronics for sensing and displays.
