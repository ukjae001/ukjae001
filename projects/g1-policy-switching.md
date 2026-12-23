# Unitree G1 · Switching motion policies

[Profile](../README.md) · [한국어](#한국어)

![SuperMimic tracking on a physical Unitree G1](../assets/g1-supermimic.webp)

### What I built

I fine-tuned SuperMimic for the 29-DoF G1 and implemented a finite-state machine to switch between SONIC walking and whole-body motions tracked by SuperMimic or BeyondMimic. For the **Supersonic** dance, SuperMimic follows the choreography. The robot prepares for the first pose, enters the motion, then hands control back to SONIC.

### What I tested

| Question | Observation |
| :--- | :--- |
| Can inference fit within a 20 ms control cycle? | On the Jetson, the SONIC planner ran asynchronously on the GPU. The SONIC encoder, decoder and SuperMimic ran on the CPU in ONNX Runtime. A 100-run CPU check of the SuperMimic jumping-jack policy averaged **2.32 ms** per inference. Across three separate timing tests, **0 of 2,199 control ticks** missed the deadline. Motor commands were disabled. |
| Does closer foot placement improve balance? | In MuJoCo I compared a baseline with a policy trained to emphasize foot placement and horizontal foot velocity near touchdown. In this comparison, foot placement improved but torso roll and pitch error after landing increased. I evaluated both to avoid selecting a policy on foot placement alone. |
| What ran on hardware? | I deployed SuperMimic on the G1. In a dance trial, the system entered the motion from SONIC and returned to SONIC after playback. I also demonstrated whole-body tracking at the Humanoid AI Center opening ceremony. |

### Why did the robot fall only in simulation?

The C++ controller kept a 50 Hz real-time schedule while the MuJoCo physics clock slowed down or paused. The policy received states that no longer matched its timing, and the robot fell. I traced the delay to four causes and fixed each one.

| Cause | Fix | Before → after |
| :--- | :--- | :--- |
| Each display update copied the whole model | Copy only the state | 11 ms → 0.15 ms per call |
| Physics waited for the window to draw | Draw in a separate thread | Longest stall 60 ms → 14 ms |
| Sleep error accumulated | Schedule against absolute deadlines | 197 Hz → 200 Hz |
| Python conversion of DDS messages was slow | Read and write the message bytes directly | 2.9 ms → 0.13 ms per step |

### Running SONIC on the robot’s own computer

The official SONIC deployment targets JetPack 6, but our G1 runs JetPack 5. Our team built a motion player on ONNX Runtime instead, with gamepad walking and four motions: wave, high five, dance and handshake.

- **Planner on the GPU.** Mean inference time fell from 114.6 ms on the CPU to 48.3 ms. Missed 50 Hz deadlines went from 15 of 1,498 to 0 of 1,501. The tracker gained little from the GPU, so it stayed on the CPU.
- **30-minute dry run.** **1 of 90,251** control ticks missed the deadline, with motor commands disabled.
- **On hardware.** Standing, walking, the four motions and the emergency stop all ran on a gantry-supported G1. Long runs with the motors active remain untested.

<a name="python"></a>

### Example · Who owns the next motion?

What happens if the operator requests another motion while a clip is playing? This standalone Python example uses a fictional event sequence. Here the first request wins until the clip finishes. The example only prints policy names. It is an educational reconstruction of the idea, with no robot interface or model weights.

```python
from enum import Enum


class Policy(Enum):
    SONIC = "SONIC"
    BEYOND = "BeyondMimic"
    SUPER = "SuperMimic"


def select_policy(active, request=None, *, finished=False):
    if finished:
        return Policy.SONIC
    if active is Policy.SONIC and request is not None:
        return request
    return active


active = Policy.SONIC
for event in [
    {"request": Policy.SUPER},
    {"request": Policy.BEYOND},
    {"finished": True},
    {"request": Policy.BEYOND},
]:
    active = select_policy(active, **event)
    print(active.value)
```

Expected output

```text
SuperMimic
SuperMimic
SONIC
BeyondMimic
```

The second request is ignored. The completion event returns control to SONIC, which can accept a new request. On hardware, joint targets, timing and balance during a switch require separate validation.

## 한국어

[프로필](../README.ko.md) · [Python 예제 보기](#python)

29자유도 G1에 맞춰 SuperMimic을 추가 학습하고 SONIC 보행과 SuperMimic·BeyondMimic의 전신 동작 사이를 전환하는 유한 상태 기계(FSM)를 구현했습니다. **Supersonic**은 SuperMimic으로 추종한 안무입니다. 첫 자세를 준비한 뒤 안무에 진입하고 재생이 끝나면 SONIC으로 복귀합니다.

| 검증 질문 | 관찰 결과 |
| :--- | :--- |
| 제어 주기 20 ms를 지킬 수 있을까? | Jetson GPU에서 SONIC 플래너를 비동기로 실행하고 CPU에서 인코더·디코더와 SuperMimic을 실행했습니다. 점핑잭 정책의 CPU 추론 100회 평균은 **2.32 ms**였습니다. 별도의 세 가지 타이밍 시험에서 **2,199회 모두** 제어 주기를 지켰습니다. 모터 명령은 발행하지 않았습니다. |
| 발을 정확히 디디면 균형도 좋아질까? | MuJoCo에서 기존 정책과 착지 전후 발 위치·수평 속도에 가중치를 준 정책을 비교했습니다. 후자는 발 위치 오차가 줄었지만 착지 후 몸통의 롤·피치 오차가 커졌습니다. 후보를 평가할 때 두 지표를 함께 살폈습니다. |
| 실물 G1에서 확인한 동작은? | 실기 시험에서 SONIC 보행 모드에서 안무에 진입해 재생 후 SONIC으로 복귀하는 과정을 확인했습니다. 휴머노이드 AI 센터 개소식에서도 전신 동작을 시연했습니다. |

### 왜 시뮬레이션에서만 넘어졌을까?

C++ 제어기는 실제 시간에 맞춰 50 Hz로 돌았지만 MuJoCo의 물리 시간은 느려지거나 멈췄습니다. 정책이 받는 상태와 시간 간격이 어긋나 로봇이 넘어졌습니다. 지연 원인 네 가지를 찾아 각각 고쳤습니다.

| 원인 | 수정 | 전 → 후 |
| :--- | :--- | :--- |
| 화면을 갱신할 때마다 모델 전체를 복사 | 상태만 복사 | 호출당 11 ms → 0.15 ms |
| 물리 루프가 창 그리기를 대기 | 화면 갱신을 별도 스레드로 분리 | 최대 정지 60 ms → 14 ms |
| sleep 오차 누적 | 절대 마감 시각 기준으로 실행 | 197 Hz → 200 Hz |
| Python의 DDS 메시지 변환 지연 | 메시지 바이트를 직접 읽고 쓰기 | 스텝당 2.9 ms → 0.13 ms |

### 기체 내 컴퓨터에서 SONIC 실행하기

SONIC 공식 배포는 JetPack 6용이지만 팀의 G1은 JetPack 5를 씁니다. 그래서 팀에서 ONNX Runtime 기반 모션 플레이어를 만들었습니다. 게임패드로 걷고 손 흔들기, 하이파이브, 춤, 악수를 실행합니다.

- **플래너는 GPU에서 실행** — 평균 추론 시간이 CPU 114.6 ms에서 48.3 ms로 줄었습니다. 50 Hz 마감을 놓친 횟수는 1,498회 중 15회에서 1,501회 중 0회가 됐습니다. 트래커는 GPU의 이득이 작아 CPU에 두었습니다.
- **30분 연속 시험** — 모터 명령을 끈 상태에서 제어 주기 **90,251회 중 1회**만 마감을 놓쳤습니다.
- **실물 시험** — 갠트리로 지지한 G1에서 서기, 걷기, 동작 네 가지, 비상 정지를 확인했습니다. 모터를 켠 장시간 시험은 아직 하지 않았습니다.

### Python 예제 설명

[예제 코드](#python)는 정책 전환 원리를 설명하기 위해 새로 작성한 독립 예제입니다. 가상의 이벤트를 넣어 실행 중인 동작이 끝날 때까지 새 요청을 무시하는 규칙을 보여줍니다. 실제 기체의 전환 동작을 검증하려면 관절 목표값과 제어 주기, 전환 중 균형까지 확인해야 합니다.

[MuJoCo & Docker](https://github.com/ukjae001/g1_sim2real)
