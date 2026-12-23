# G1 AirPods · From phone motion to wrist targets

[Profile](../README.md) · [한국어](#한국어) · [Team paper and logs](https://github.com/sesepark/smartphone-g1-teleop) · [Trial replay](https://sesepark.github.io/smartphone-g1-teleop/)

### What I worked on

Our team explored phones and AirPods as wearable motion inputs. I worked on mapping phone motion to wrist targets and improving how the inverse kinematics solver recovers when an arm reaches a joint limit.

**Three-phone experiment.** We used one phone in each hand and a third on the belt. We aligned the sensor frames, estimated human pose with IMUCoCo and converted arm directions into G1 joint targets for SONIC. The supported G1 tracked both arms continuously for about 2 minutes 50 seconds in one trial. The team submitted this smartphone study to KRoC 2027.

**Why position matters.** Holding a phone at a fixed orientation still leaves room to move the elbow. We explored using position information to reduce that ambiguity. The example below isolates the geometry of a position-based wrist target from the rest of the pipeline.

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

[Python 예제 보기](#python)

스마트폰과 AirPods를 동작 입력 장치로 사용하는 방법을 팀에서 탐구했습니다. 저는 휴대폰 움직임을 손목 목표 위치로 변환하고, 관절 한계에 도달한 팔이 속도를 제한하면서 복귀하도록 역기구학 코드를 개선했습니다.

**KRoC 2027에 투고한 실험**에서는 양손에 스마트폰을 한 대씩 들고 허리에 한 대를 부착했습니다. 센서 좌표계를 정렬하고 IMUCoCo로 자세를 추정한 뒤, 사람의 팔 방향을 G1의 관절 목표로 변환해 SONIC에 전달했습니다. 낙상 방지 장치로 지지한 실물 G1에서 양팔을 약 2분 50초 동안 연속으로 제어한 기록이 있습니다.

휴대폰의 방향을 그대로 유지하면서도 팔꿈치를 움직일 수 있습니다. 이 모호성을 줄이기 위해 위치 정보를 함께 쓰는 방법을 살펴봤습니다. 위 예제는 이미 위치를 알고 있다고 가정하고, 가상의 좌표로 손목 목표를 계산합니다. 좌표계를 90도 회전하고 이동량을 절반으로 줄이면 휴대폰의 x축 방향 8 cm 이동이 로봇의 y축 방향 4 cm 이동으로 바뀝니다. 실제 관절각을 구하고 도달 가능성을 검사하는 단계는 별도로 필요합니다.
