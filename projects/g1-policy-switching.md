# Unitree G1 · From a general motion tracker to whole-body dance

[Profile](../README.md) · [한국어](#한국어)

![SuperMimic tracking on a physical Unitree G1](../assets/g1-supermimic.webp)

A humanoid falls if it simply replays recorded joint angles. A **motion tracker** is a learned policy that follows a reference motion while keeping balance. A *general* tracker follows many motions with one policy. A *motion-specific* tracker is trained for one motion.

### Why use both?

Our team started with NVIDIA’s SONIC as the general tracker. In simulation it completed **55 of 58** clips selected from the BONES-SEED motion dataset with no extra training, but it could not jump. We kept SONIC for walking and everyday gestures, and trained separate policies for the harder motions.

### My contribution

- **Policy switching.** I implemented the state machine that moves from SONIC walking to a SuperMimic or BeyondMimic motion and back. The robot stops, prepares the first pose, plays the motion and returns to walking.
- **Training and selection.** I fine-tuned SuperMimic for the 29-joint G1 and compared candidates for the **Supersonic** dance using video, joint error and body drift.
- **Onboard inference.** I split the work inside the robot’s Jetson computer, with the walking planner on the GPU and the tracker on the CPU.
- **Simulation timing.** I found why the robot kept falling in the MuJoCo simulator and fixed four causes of delay.
- **Evaluation.** After watching the real robot’s ankles give way as it lowered its body, I proposed scoring foot placement and balance recovery separately.

SONIC, BeyondMimic and SuperMimic are existing methods. The motion player as a whole was a team effort within SHAPE. Its code is not public. [G1 Sim2Real](https://github.com/ukjae001/g1_sim2real) is my earlier public workspace for testing single-motion policies in MuJoCo and deploying them through a C++ controller.

### Does a more accurate step mean better balance?

My hypothesis was that landing the foot closer to its target would help the robot recover. Two policies were trained from the same starting weights, one with an added reward for foot placement and speed near touchdown, then compared in MuJoCo.

| Dance segment from 8.87 to 11.53 s | Without landing reward | With landing reward |
| :--- | ---: | ---: |
| Horizontal foot position error, weighted toward touchdown (RMSE) | 100.5 mm | **43.1 mm** |
| Torso roll and pitch error, 300 ms after landing | **15.8°** | 18.0° |
| Landings within 0.8 s that match no planned step (a proxy for corrective steps) | **1.3** | 2.0 |

**The foot landed closer to its target, but balance did not improve.** I therefore did not select a policy on foot accuracy alone. The values average three starting directions from one training seed. The last two rows follow a single left-foot landing, so the result cannot settle the general question. An earlier pair of dance runs showed the same tension: mean joint error fell from 0.137 to 0.129 rad while the final horizontal drift grew from 2.06 to 3.17 m.

### Timing and hardware

| Question | Observation |
| :--- | :--- |
| Can inference fit within a 20 ms control cycle? | On the Jetson, the SONIC planner ran asynchronously on the GPU. The SONIC encoder, decoder and SuperMimic ran on the CPU in ONNX Runtime. A 100-run CPU check of the SuperMimic jumping-jack policy averaged **2.32 ms** per inference. Across three short timing tests, about 44 s in total, **0 of 2,199 control ticks** missed the deadline. These used prepared inputs with motor commands disabled, so they check computing time and not balance. |
| What ran on hardware? | On a gantry-supported G1, the system entered the Supersonic dance from SONIC, played it for about 40 s and returned to SONIC. The ankles were unstable while the body was low, which led to the landing study above. At the Humanoid AI Center opening ceremony, I demonstrated other motions, made by retargeting human movement to the G1. Supersonic was not part of that show. |

### Why did the robot keep falling in MuJoCo?

The C++ controller kept a 50 Hz real-time schedule while the MuJoCo physics clock slowed down or paused. The policy received states that no longer matched its timing, and the robot fell. The display problem alone slowed physics to about **0.4 times** real time. I traced the delay to four causes and fixed each one.

| Cause | Fix | Before → after |
| :--- | :--- | :--- |
| Each display update copied the whole model | Copy only the state | 11 ms → 0.15 ms per call |
| Physics waited for the window to draw | Draw in a separate thread | Longest stall 60 ms → 14 ms |
| Sleep error accumulated | Schedule against absolute deadlines | 197 Hz → 200 Hz |
| Python conversion of DDS messages was slow | Read and write the message bytes directly | 2.9 ms → 0.13 ms per step |

*These are diagnostic measurements from one laptop, and our notes do not record how many times each was repeated. The 60 ms and 14 ms stalls were measured while window drawing was deliberately blocked. The changes passed four communication tests. The notes do not include a before-and-after count of falls in full sessions.*

### Running SONIC on the robot’s own computer

The official SONIC deployment targets JetPack 6, but our G1 runs JetPack 5. Our team built a motion player on ONNX Runtime instead, with gamepad walking and four motions: wave, high five, dance and handshake.

- **Planner on the GPU.** Mean inference time fell from 114.6 ms on the CPU to 48.3 ms. Missed 50 Hz deadlines went from 15 of 1,498 to 0 of 1,501, counted over about 30 s per setup. The tracker gained little from the GPU, so it stayed on the CPU.
- **30-minute dry run.** This is our strongest timing evidence. In one continuous run that repeated the four motions 22 times, **1 of 90,251** control ticks missed the deadline. Motor commands were disabled.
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

녹화한 관절 각도를 그대로 재생하면 휴머노이드는 넘어집니다. **모션 트래커**는 균형을 잡으면서 기준 동작을 따라가도록 학습한 정책입니다. *범용* 트래커는 정책 하나로 여러 동작을 따라가고, *동작 전용* 트래커는 한 동작에 맞춰 학습합니다.

### 왜 두 가지를 함께 썼을까?

팀에서는 NVIDIA의 SONIC을 범용 트래커로 사용했습니다. 시뮬레이션에서 BONES-SEED 데이터셋에서 고른 동작 **58개 중 55개**를 추가 학습 없이 수행했지만 점프는 하지 못했습니다. 그래서 보행과 일상적인 동작은 SONIC에 맡기고, 어려운 동작은 전용 정책을 따로 학습했습니다.

### 내가 기여한 부분

- **정책 전환** — SONIC 보행에서 SuperMimic·BeyondMimic 동작으로 넘어갔다가 다시 보행으로 돌아오는 유한 상태 기계(FSM)를 구현했습니다. 로봇이 멈춰 첫 자세를 준비하고, 동작을 마치면 보행으로 복귀합니다.
- **학습과 후보 선정** — 29자유도 G1에 맞춰 SuperMimic을 추가 학습하고, **Supersonic** 안무 후보를 영상과 관절 오차, 몸체 이동 오차로 비교했습니다.
- **기체 내 추론** — 로봇에 내장된 Jetson에서 보행 플래너는 GPU에, 트래커는 CPU에 배치했습니다.
- **시뮬레이션 시간 문제 해결** — 시뮬레이터 MuJoCo에서 로봇이 계속 넘어지는 원인을 찾고 지연 원인 네 가지를 고쳤습니다.
- **평가 방법 제안** — 실물 로봇이 몸을 낮출 때 발목이 무너지는 것을 보고, 발 위치의 정확도와 균형 회복을 따로 평가하자고 제안했습니다.

SONIC, BeyondMimic, SuperMimic은 기존 연구입니다. 모션 플레이어 전체는 SHAPE 팀이 함께 만들었습니다. 이 코드는 공개돼 있지 않습니다. [G1 Sim2Real](https://github.com/ukjae001/g1_sim2real)은 동작 전용 정책을 MuJoCo에서 시험하고 C++ 제어기로 배포하던 이전 공개 작업입니다.

### 발을 정확히 디디면 균형도 좋아질까?

발이 목표에 가깝게 착지하면 자세도 빨리 회복할 것이라는 가설을 세웠습니다. 같은 가중치에서 출발해 한쪽에만 착지 전후의 발 위치와 속도에 대한 보상을 더해 학습하고 MuJoCo에서 비교했습니다.

| 안무 8.87~11.53초 구간 | 착지 보상 없음 | 착지 보상 추가 |
| :--- | ---: | ---: |
| 착지 시점에 가중치를 둔 발의 수평 위치 오차 (RMSE) | 100.5 mm | **43.1 mm** |
| 착지 300 ms 후 몸통 롤·피치 오차 | **15.8°** | 18.0° |
| 이후 0.8초 동안 계획과 맞지 않은 추가 착지 (보정 스텝의 간접 지표) | **1.3회** | 2.0회 |

**발은 목표에 더 가까워졌지만 균형은 나아지지 않았습니다.** 그래서 발 위치만으로 정책을 고르지 않았습니다. 학습 시드 하나로 세 방향에서 재생한 평균이고, 아래 두 지표는 같은 왼발 착지 한 번을 본 값입니다. 일반적인 결론을 내리기에는 부족합니다. 앞서 비교한 두 안무 학습에서도 관절 평균 오차는 0.137에서 0.129 rad로 줄었지만 종료 시 수평 위치 오차는 2.06에서 3.17 m로 커졌습니다.

### 제어 주기와 실물 시험

| 검증 질문 | 관찰 결과 |
| :--- | :--- |
| 제어 주기 20 ms를 지킬 수 있을까? | Jetson GPU에서 SONIC 플래너를 비동기로 실행하고 CPU에서 인코더·디코더와 SuperMimic을 실행했습니다. 점핑잭 정책의 CPU 추론 100회 평균은 **2.32 ms**였습니다. 별도의 짧은 시험 세 가지(합계 약 44초)에서 **2,199회 모두** 제어 주기를 지켰습니다. 모터 명령을 끄고 준비된 입력으로 계산 시간만 확인한 시험이며, 균형을 검증한 것은 아닙니다. |
| 실물 G1에서 확인한 동작은? | 갠트리로 지지한 G1이 SONIC에서 Supersonic 안무로 진입해 약 40초 동안 재생한 뒤 SONIC으로 복귀했습니다. 몸을 낮춘 구간에서는 발목이 불안정했고, 이 관찰이 위의 착지 실험으로 이어졌습니다. 휴머노이드 AI 센터 개소식에서는 Supersonic 대신, 사람의 동작을 G1에 맞게 변환(리타게팅)한 다른 동작들을 시연했습니다. |

### 왜 MuJoCo에서 계속 넘어졌을까?

C++ 제어기는 실제 시간에 맞춰 50 Hz로 돌았지만 MuJoCo의 물리 시간은 느려지거나 멈췄습니다. 정책이 받는 상태와 시간 간격이 어긋나 로봇이 넘어졌습니다. 화면 갱신 문제만으로도 물리 시간이 실제 시간의 약 **0.4배**로 느려졌습니다. 지연 원인 네 가지를 찾아 각각 고쳤습니다.

| 원인 | 수정 | 전 → 후 |
| :--- | :--- | :--- |
| 화면을 갱신할 때마다 모델 전체를 복사 | 상태만 복사 | 호출당 11 ms → 0.15 ms |
| 물리 루프가 창 그리기를 대기 | 화면 갱신을 별도 스레드로 분리 | 최대 정지 60 ms → 14 ms |
| sleep 오차 누적 | 절대 마감 시각 기준으로 실행 | 197 Hz → 200 Hz |
| Python의 DDS 메시지 변환 지연 | 메시지 바이트를 직접 읽고 쓰기 | 스텝당 2.9 ms → 0.13 ms |

*노트북 한 대에서 원인을 찾으려고 잰 값이며, 항목별 반복 횟수는 기록에 남아 있지 않습니다. 정지 시간 60 ms와 14 ms는 창 그리기를 일부러 막은 상태에서 측정했습니다. 수정한 코드는 통신 시험 네 가지를 통과했습니다. 전체 실행에서 넘어진 횟수를 수정 전후로 비교한 값도 기록에 없습니다.*

### 기체 내 컴퓨터에서 SONIC 실행하기

SONIC 공식 배포는 JetPack 6용이지만 팀의 G1은 JetPack 5를 씁니다. 그래서 팀에서 ONNX Runtime 기반 모션 플레이어를 만들었습니다. 게임패드로 걷고 손 흔들기, 하이파이브, 춤, 악수를 실행합니다.

- **플래너는 GPU에서 실행** — 평균 추론 시간이 CPU 114.6 ms에서 48.3 ms로 줄었습니다. 설정별로 약 30초 동안 센 결과, 50 Hz 마감을 놓친 횟수는 1,498회 중 15회에서 1,501회 중 0회가 됐습니다. 트래커는 GPU의 이득이 작아 CPU에 두었습니다.
- **30분 연속 시험** — 제어 주기에 관한 가장 강한 근거입니다. 모터 명령을 끄고 동작 네 가지를 22번 반복한 한 차례의 연속 시험에서 **90,251회 중 1회**만 마감을 놓쳤습니다.
- **실물 시험** — 갠트리로 지지한 G1에서 서기, 걷기, 동작 네 가지, 비상 정지를 확인했습니다. 모터를 켠 장시간 시험은 아직 하지 않았습니다.

### Python 예제 설명

[예제 코드](#python)는 정책 전환 원리를 설명하기 위해 새로 작성한 독립 예제입니다. 가상의 이벤트를 넣어 실행 중인 동작이 끝날 때까지 새 요청을 무시하는 규칙을 보여줍니다. 실제 기체의 전환 동작을 검증하려면 관절 목표값과 제어 주기, 전환 중 균형까지 확인해야 합니다.
