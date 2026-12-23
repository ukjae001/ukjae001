# G1 AirPods · From phone motion to wrist targets

[Profile](../README.md) · [한국어](#한국어) · [Team paper and logs](https://github.com/sesepark/smartphone-g1-teleop) · [Trial replay](https://sesepark.github.io/smartphone-g1-teleop/)

![SONIC dual-arm prototype](../assets/g1-teleop-masked.webp)

*SONIC prototype. The three-phone experiment has a separate [trial replay](https://sesepark.github.io/smartphone-g1-teleop/).*

### What I worked on

Our team explored phones and AirPods as wearable motion inputs. In a single-arm prototype, I mapped ARKit position estimates to wrist targets. I also modified the inverse kinematics solver to limit joint speed as the arm moves away from a joint limit.

**Three-phone experiment.** We used one phone in each hand and a third on the belt. We aligned the sensor frames, estimated human pose with IMUCoCo and converted arm directions into G1 joint targets for SONIC. The last trial on a gantry-supported G1 lasted about **2 min 50 s** from stream start to stop. The [replay](https://sesepark.github.io/smartphone-g1-teleop/) shows estimated human poses and robot targets. We documented input gaps and the automatic stop in the [experiment records](https://github.com/sesepark/smartphone-g1-teleop/blob/main/EVIDENCE.md).

**[Hand-Held Smartphone Teleoperation of a G1 Humanoid Upper Body](https://github.com/sesepark/smartphone-g1-teleop/blob/main/paper/KRoC2027_handheld_smartphone_G1_teleoperation.pdf)**  
Sanghyun An, **Jae Wook Kang**, Sehwan Park · Submitted to KRoC 2027

**Why position matters.** Holding a phone at a fixed orientation still leaves room to move the elbow. We explored using position information to reduce that ambiguity. In an offline replay of three one-arm recordings, adding the phone’s AR position lowered the arm elevation error in two and raised it in one. Wrist jerk rose 1.3–3.3×, so the motion became rougher. This elbow method [has not run on the robot](https://github.com/sesepark/smartphone-g1-teleop#what-was-verified-on-the-real-robot). The example below isolates the geometry of a position-based wrist target from the rest of the pipeline.

<a name="python"></a>

### Example · Mapping a displacement between frames

This standalone Python example uses invented positions in metres and a fixed 90-degree rotation about the vertical axis. The phone’s starting position maps to the robot’s initial wrist target. Only displacement from that position affects the output. The code assumes position estimates are already available and does not derive them from AirPods or raw IMU readings.

```python
def wrist_target(phone_start, phone_now, wrist_start, scale=1.0):
    x0, y0, z0 = phone_start
    x, y, z = phone_now
    dx, dy, dz = x - x0, y - y0, z - z0
    # Rotate the phone displacement by +90 degrees about z.
    wx, wy, wz = wrist_start
    return wx - scale * dy, wy + scale * dx, wz + scale * dz


start = (0.10, 0.20, 0.50)
wrist = (0.30, 0.10, 0.80)
for position in [start, (0.18, 0.20, 0.54)]:
    target = wrist_target(start, position, wrist, scale=0.5)
    print(tuple(round(value, 3) for value in target))
```

Expected wrist targets in metres

```text
(0.3, 0.1, 0.8)
(0.3, 0.14, 0.82)
```

An 8 cm displacement along the phone frame’s x-axis becomes 4 cm along the robot frame’s y-axis. A 4 cm rise becomes 2 cm. The result is a target point. Joint angles and reachability are separate inverse kinematics problems.

## 한국어

[프로필](../README.ko.md) · [Python 예제 보기](#python)

스마트폰과 AirPods를 동작 입력 장치로 사용하는 방법을 팀에서 탐구했습니다. 저는 한쪽 팔을 조작하는 시제품에서 ARKit 위치 추정값을 손목 목표 좌표로 변환하고, 관절 한계에 도달한 팔이 속도를 제한하면서 복귀하도록 역기구학 코드를 개선했습니다.

**KRoC 2027에 투고한 실험**에서는 양손에 스마트폰을 한 대씩 들고 허리에 한 대를 부착했습니다. 센서 좌표계를 정렬하고 IMUCoCo로 자세를 추정한 뒤, 사람의 팔 방향을 G1의 관절 목표로 변환해 SONIC에 전달했습니다. 낙상 방지 장치로 지지한 실물 G1의 마지막 시험은 스트리밍 시작부터 종료까지 약 **2분 50초**였습니다. [다시 보기](https://sesepark.github.io/smartphone-g1-teleop/)에는 추정된 사람의 자세와 로봇의 목표 자세가 표시됩니다. 입력이 끊긴 구간과 자동 정지 시점은 [팀 실험 기록](https://github.com/sesepark/smartphone-g1-teleop/blob/main/EVIDENCE.md)에서 확인할 수 있습니다.

휴대폰의 방향을 그대로 유지하면서도 팔꿈치를 움직일 수 있습니다. 이 모호성을 줄이기 위해 위치 정보를 함께 쓰는 방법을 살펴봤습니다. 한쪽 팔 기록 세 개를 오프라인으로 재생해 비교하니, AR 위치를 더했을 때 팔 들기 각도 오차가 두 기록에서는 줄고 한 기록에서는 늘었습니다. 손목 저크도 1.3~3.3배로 커져 동작이 거칠어졌습니다. 이 팔꿈치 추정 방법은 [아직 실물 로봇에서 실행하지 않았습니다](https://github.com/sesepark/smartphone-g1-teleop#what-was-verified-on-the-real-robot).

위 예제는 이미 위치를 알고 있다고 가정하고, 가상의 좌표로 손목 목표를 계산합니다. 좌표계를 90도 회전하고 이동량을 절반으로 줄이면 휴대폰의 x축 방향 8 cm 이동이 로봇의 y축 방향 4 cm 이동으로 바뀝니다. 실제 관절각을 구하고 도달 가능성을 검사하는 단계는 별도로 필요합니다.
