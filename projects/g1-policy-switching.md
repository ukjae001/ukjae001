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

위 코드는 정책 전환 원리를 설명하기 위해 새로 작성한 독립 예제입니다. 가상의 이벤트를 넣어 실행 중인 동작이 끝날 때까지 새 요청을 무시하는 규칙을 보여줍니다. 실제 기체의 전환 동작을 검증하려면 관절 목표값과 제어 주기, 전환 중 균형까지 확인해야 합니다.

[MuJoCo & Docker](https://github.com/ukjae001/g1_sim2real)
