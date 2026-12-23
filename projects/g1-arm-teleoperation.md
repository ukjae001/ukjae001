# G1 AirPods · From phone motion to wrist targets

[Profile](../README.md) · [한국어](#한국어) · [Team paper and logs](https://github.com/sesepark/smartphone-g1-teleop) · [Trial replay](https://sesepark.github.io/smartphone-g1-teleop/)

![SONIC dual-arm prototype](../assets/g1-teleop-masked.webp)

*SONIC prototype. The three-phone experiment has a separate [trial replay](https://sesepark.github.io/smartphone-g1-teleop/).*

Teleoperating a humanoid usually takes a motion-capture suit or a VR headset. Our team asked how far everyday devices such as phones and AirPods could go. The robot trials reported here used phones only.

### My contribution

- **Position to wrist target.** In a single-arm prototype, I converted the iPhone’s ARKit position into a wrist target for the G1 and solved the arm’s inverse kinematics within joint limits.
- **Recovering a stuck arm.** Overhead motion could push the arm into a joint limit that the solver never left. If the error stays above **15° for 0.5 s**, the solver now also tries again from the home pose, and the arm moves back at a limited speed. The rule was active in the final three-phone run.
- **Keeping up with live input.** I added GPU inference for the pose model and traced a slowdown to the simulator window running on the integrated GPU.

IMUCoCo estimates the human pose and NVIDIA’s SONIC controls the robot’s whole body. Both are existing work. The robot trials and the paper below were a joint team effort.

### What the team tested on the robot

| Trial on a gantry-supported G1 | Result |
| :--- | :--- |
| One phone, 21 November 2026 | The right arm followed. When the phone app was closed, the controller issued a stop command **0.976 s** after the last input. |
| Three phones, 22 November 2026 | Both arms followed in seven runs. In the last run, pose estimation ran at **60 frames/s** with a 95th-percentile latency of 114 ms, measured over 10 s. This excludes the controller and robot response. |

**Three-phone setup.** We used one phone in each hand and a third on the belt. We aligned the sensor frames, estimated human pose with IMUCoCo and converted arm directions into G1 joint targets for SONIC. The last trial on a gantry-supported G1 lasted about **2 min 50 s** from stream start to stop. The [replay](https://sesepark.github.io/smartphone-g1-teleop/) shows estimated human poses and robot targets. We documented input gaps and the automatic stop in the [experiment records](https://github.com/sesepark/smartphone-g1-teleop/blob/main/EVIDENCE.md).

**[Hand-Held Smartphone Teleoperation of a G1 Humanoid Upper Body](https://github.com/sesepark/smartphone-g1-teleop/blob/main/paper/KRoC2027_handheld_smartphone_G1_teleoperation.pdf)**  
Sanghyun An, **Jae Wook Kang**, Sehwan Park · Submitted to the Korea Robotics Society Annual Conference (KRoC) 2027

**Why position matters.** Holding a phone at a fixed orientation still leaves room to move the elbow. We explored using position information to reduce that ambiguity. In an offline replay of three one-arm recordings, adding the phone’s AR position lowered the arm elevation error in two and raised it in one. Wrist jerk rose 1.3–3.3×, so the motion became rougher. This elbow method [has not run on the robot](https://github.com/sesepark/smartphone-g1-teleop#what-was-verified-on-the-real-robot).

## 한국어

[프로필](../README.ko.md)

휴머노이드를 원격조작하려면 보통 모션캡처 슈트나 VR 헤드셋이 필요합니다. 팀에서는 스마트폰과 AirPods 같은 일상 기기로 어디까지 가능한지 살펴봤습니다. 이 페이지의 실물 시험에는 스마트폰만 사용했습니다.

### 내가 기여한 부분

- **위치를 손목 목표로 변환** — 한쪽 팔 시제품에서 iPhone의 ARKit 위치를 G1의 손목 목표로 바꾸고, 관절 한계 안에서 팔의 역기구학을 풀었습니다.
- **관절 한계에 걸린 팔 복귀** — 팔을 머리 위로 들면 관절 한계에 걸려 빠져나오지 못하는 경우가 있었습니다. 오차가 **0.5초 동안 15°를 넘으면** 기본 자세에서도 해를 다시 구하고, 제한된 속도로 복귀하도록 고쳤습니다. 이 규칙은 스마트폰 세 대를 사용한 마지막 시험에 적용됐습니다.
- **실시간 처리 속도 개선** — 자세 추정 모델을 GPU에서 실행할 수 있게 하고, 처리 속도가 떨어진 원인이 내장 GPU에서 돌아가던 시뮬레이터 창이라는 것을 찾았습니다.

사람의 자세 추정에는 IMUCoCo를, 로봇의 전신 제어에는 NVIDIA SONIC을 사용했습니다. 둘 다 기존 연구입니다. 실물 시험과 아래 논문은 팀이 함께 진행했습니다.

### 팀이 실물 로봇에서 확인한 결과

| 갠트리로 지지한 G1 시험 | 결과 |
| :--- | :--- |
| 스마트폰 한 대, 2026년 11월 21일 | 오른팔이 움직임을 따라왔습니다. 앱을 종료하자 마지막 입력 **0.976초** 뒤에 제어기가 정지 명령을 보냈습니다. |
| 스마트폰 세 대, 2026년 11월 22일 | 일곱 차례 시험에서 양팔이 움직임을 따라왔습니다. 마지막 시험의 10초 구간에서 자세 추정은 **초당 60프레임**, 95백분위 지연은 114 ms였습니다. 제어기와 로봇의 반응 시간은 포함하지 않습니다. |

**KRoC 2027에 투고한 실험**에서는 양손에 스마트폰을 한 대씩 들고 허리에 한 대를 부착했습니다. 센서 좌표계를 정렬하고 IMUCoCo로 자세를 추정한 뒤, 사람의 팔 방향을 G1의 관절 목표로 변환해 SONIC에 전달했습니다. 갠트리로 지지한 실물 G1의 마지막 시험은 스트리밍 시작부터 종료까지 약 **2분 50초**였습니다. [다시 보기](https://sesepark.github.io/smartphone-g1-teleop/)에는 추정된 사람의 자세와 로봇의 목표 자세가 표시됩니다. 입력이 끊긴 구간과 자동 정지 시점은 [팀 실험 기록](https://github.com/sesepark/smartphone-g1-teleop/blob/main/EVIDENCE.md)에서 확인할 수 있습니다.

**[Hand-Held Smartphone Teleoperation of a G1 Humanoid Upper Body](https://github.com/sesepark/smartphone-g1-teleop/blob/main/paper/KRoC2027_handheld_smartphone_G1_teleoperation.pdf)**  
Sanghyun An, **Jae Wook Kang**, Sehwan Park · 한국로봇종합학술대회(KRoC) 2027 투고

휴대폰의 방향을 그대로 유지하면서도 팔꿈치를 움직일 수 있습니다. 이 모호성을 줄이기 위해 위치 정보를 함께 쓰는 방법을 살펴봤습니다. 한쪽 팔 기록 세 개를 오프라인으로 재생해 비교하니, AR 위치를 더했을 때 팔 들기 각도 오차가 두 기록에서는 줄고 한 기록에서는 늘었습니다. 손목 저크도 1.3~3.3배로 커져 동작이 거칠어졌습니다. 이 팔꿈치 추정 방법은 [아직 실물 로봇에서 실행하지 않았습니다](https://github.com/sesepark/smartphone-g1-teleop#what-was-verified-on-the-real-robot).
