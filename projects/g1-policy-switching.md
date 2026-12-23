# Unitree G1 · Switching motion policies

[Profile](../README.md) · [한국어](#한국어)

![SuperMimic tracking on a physical Unitree G1](../assets/g1-supermimic.webp)

### What I built

I fine-tuned a SuperMimic policy in Isaac Lab and deployed it on a physical G1. I implemented a finite-state machine (FSM) to switch between SONIC, BeyondMimic, SuperMimic and SuperSONIC. For wireless operation, I ran the kinematic planner on the Jetson GPU and kept the SONIC encoder, decoder and SuperMimic inference on the CPU.

Two checks mattered during development. Could inference finish in time? Could the robot recover its posture after landing? In a preflight test, concurrent inference met the 20 ms deadline in all 2,199 cycles. In MuJoCo, a candidate with more accurate foot placement showed a larger torso orientation error after landing. I proposed evaluating landing and recovery separately.

<a name="python"></a>

### Example · Who owns the next motion?

What happens if the operator requests another motion while a clip is playing? This standalone Python example uses a fictional event sequence. Here the first request wins until the clip finishes. The example only prints policy names. It is an educational reconstruction of the idea, with no robot interface or model weights.

```python
from enum import Enum


class Policy(Enum):
    SONIC = "SONIC"
    BEYOND = "BeyondMimic"
    SUPER = "SuperMimic"
    SUPERSONIC = "SuperSONIC"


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
    {"request": Policy.SUPERSONIC},
]:
    active = select_policy(active, **event)
    print(active.value)
```

Expected output

```text
SuperMimic
SuperMimic
SONIC
SuperSONIC
```

The second request is ignored. The completion event returns control to SONIC, which can accept a new request. On hardware, joint targets, timing and balance during a switch require separate validation.

## 한국어

[Python 예제 보기](#python)

Isaac Lab에서 SuperMimic 정책을 추가 학습하고 실물 G1에 배포했습니다. 네 가지 정책 사이의 전환을 관리하는 FSM을 구현했고, 무선 운용을 위해 Jetson의 GPU에 동작 계획을, CPU에 SONIC 인코더·디코더와 SuperMimic 추론을 배치했습니다.

모터 구동 전 동시 추론 시험에서는 2,199회 모두 20 ms 안에 계산을 마쳤습니다. MuJoCo에서는 발을 더 정확하게 디딘 후보가 착지 후 몸통 각도에서 더 큰 오차를 보였습니다. 이 결과를 바탕으로 착지 위치와 이후의 자세 회복을 따로 평가하는 방법을 제안했습니다.

위 코드는 정책 전환 원리를 설명하기 위해 새로 작성한 독립 예제입니다. 가상의 이벤트를 넣어 실행 중인 동작이 끝날 때까지 새 요청을 무시하는 규칙을 보여줍니다. 실제 기체의 전환 동작을 검증하려면 관절 목표값과 제어 주기, 전환 중 균형까지 확인해야 합니다.

[MuJoCo & Docker](https://github.com/ukjae001/g1_sim2real)
