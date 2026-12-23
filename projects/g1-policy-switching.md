# Unitree G1 · From a general motion tracker to whole-body dance

[Profile](../README.md) · [한국어](#한국어)

![SuperMimic tracking on a physical Unitree G1](../assets/g1-supermimic.webp)

A humanoid falls if it simply replays recorded joint angles. A **motion tracker** is a learned policy that follows a reference motion while keeping balance. A *general* tracker follows many motions with one policy. A *motion-specific* tracker is trained for one motion.

### Why use both?

Our team started with NVIDIA’s SONIC as the general tracker. In simulation it completed **55 of 58** clips selected from the BONES-SEED motion dataset with no extra training, but it could not jump. We kept SONIC for walking and everyday gestures, and trained separate policies for the harder motions.

### My contribution

- **Policy switching.** I implemented the state machine that moves from SONIC walking to a SuperMimic or BeyondMimic motion and back. The robot stops, prepares the first pose, plays the motion and returns to walking.
- **Training and evaluation.** I fine-tuned SuperMimic for the 29-joint G1 to track the **Supersonic** dance. After watching the real robot’s ankles give way as it lowered its body, I proposed scoring foot placement and balance recovery separately.
- **Onboard inference.** I split the work inside the robot’s Jetson computer, with the walking planner on the GPU and the tracker on the CPU.
- **Simulation debugging.** I investigated why the robot kept falling in the MuJoCo simulator and fixed the delays that slowed its physics clock.

SONIC, BeyondMimic and SuperMimic are existing methods. The motion player that runs them was a SHAPE team effort, and its code is private. My earlier public workspace, [G1 Sim2Real](https://github.com/ukjae001/g1_sim2real), covers single-motion policies in MuJoCo and on a C++ controller.

### Does a more accurate step mean better balance?

My hypothesis was that landing the foot closer to its target would help the robot recover. Two policies were trained from the same starting weights, one with an added reward for foot placement and speed near touchdown, then compared in MuJoCo.

| Dance segment from 8.87 to 11.53 s | Without landing reward | With landing reward |
| :--- | ---: | ---: |
| Horizontal foot position error, weighted toward touchdown (RMSE) | 100.5 mm | **43.1 mm** |
| Torso roll and pitch error, 300 ms after landing | **15.8°** | 18.0° |
| Landings within 0.8 s that match no planned step (a proxy for corrective steps) | **1.3** | 2.0 |

**The foot landed closer to its target, but balance did not improve.** I therefore did not select a policy on foot accuracy alone. The values average three starting directions from one training seed. The last two rows follow a single left-foot landing, so the result cannot settle the general question.

### Running on the robot’s own computer

Each control step must finish within **20 ms**. The official SONIC deployment targets JetPack 6, but our G1 runs JetPack 5, so our team built a motion player on ONNX Runtime. I put the slow walking planner on the GPU and kept the tracker on the CPU.

- **Planner on the GPU.** Mean inference time fell from **114.6 to 48.3 ms**. Over about 30 s per setup, missed deadlines went from 15 of 1,498 to 0 of 1,501.
- **30-minute run.** With motor commands disabled, **1 of 90,251** control steps missed the deadline.
- **SuperMimic.** Added later, it averaged **2.32 ms** per inference on the CPU over 100 runs.
- **On hardware.** On a gantry-supported G1, the system entered the Supersonic dance from SONIC, played it for about 40 s and returned to SONIC. The ankles were unstable while the body was low, which led to the landing study above. Long runs with the motors active remain untested.

### Why did the robot keep falling in MuJoCo?

The controller ran in real time at 50 Hz, but the simulated physics slowed down or paused. The policy then received states that no longer matched its timing. The display problem alone slowed physics to about **0.4 times** real time.

| Cause | Fix | Before → after |
| :--- | :--- | :--- |
| Each display update copied the whole model | Copy only the state | 11 → 0.15 ms per call |
| Physics waited for the window to draw | Draw in a separate thread | 60 → 14 ms longest stall, with drawing deliberately blocked |
| Python conversion of robot messages was slow | Read and write the message bytes directly | 2.9 → 0.13 ms per step |

*Diagnostic measurements on one laptop, with no recorded repeat counts. The notes do not compare the number of falls before and after, so timing may not be the only cause.*

## 한국어

[프로필](../README.ko.md)

녹화한 관절 각도를 그대로 재생하면 휴머노이드는 넘어집니다. **모션 트래커**는 균형을 잡으면서 기준 동작을 따라가도록 학습한 정책입니다. *범용* 트래커는 정책 하나로 여러 동작을 따라가고, *동작 전용* 트래커는 한 동작에 맞춰 학습합니다.

### 왜 두 가지를 함께 썼을까?

팀에서는 NVIDIA의 SONIC을 범용 트래커로 사용했습니다. 시뮬레이션에서 BONES-SEED 데이터셋에서 고른 동작 **58개 중 55개**를 추가 학습 없이 수행했지만 점프는 하지 못했습니다. 그래서 보행과 일상적인 동작은 SONIC에 맡기고, 어려운 동작은 전용 정책을 따로 학습했습니다.

### 내가 기여한 부분

- **정책 전환** — SONIC 보행에서 SuperMimic·BeyondMimic 동작으로 넘어갔다가 다시 보행으로 돌아오는 유한 상태 기계(FSM)를 구현했습니다. 로봇이 멈춰 첫 자세를 준비하고, 동작을 마치면 보행으로 복귀합니다.
- **학습과 평가** — 29자유도 G1이 **Supersonic** 안무를 추종하도록 SuperMimic을 추가 학습했습니다. 실물 로봇이 몸을 낮출 때 발목이 무너지는 것을 보고, 발 위치의 정확도와 균형 회복을 따로 평가하자고 제안했습니다.
- **기체 내 추론** — 로봇에 내장된 Jetson에서 보행 플래너는 GPU에, 트래커는 CPU에 배치했습니다.
- **시뮬레이션 디버깅** — 시뮬레이터 MuJoCo에서 로봇이 계속 넘어지는 이유를 조사하고, 물리 시간을 늦추던 지연을 고쳤습니다.

SONIC, BeyondMimic, SuperMimic은 기존 연구입니다. 이를 실행하는 모션 플레이어는 SHAPE 팀이 함께 만들었고 코드는 비공개입니다. 이전에 공개한 [G1 Sim2Real](https://github.com/ukjae001/g1_sim2real)에서는 동작 전용 정책을 MuJoCo와 C++ 제어기에서 다뤘습니다.

### 발을 정확히 디디면 균형도 좋아질까?

발이 목표에 가깝게 착지하면 자세도 빨리 회복할 것이라는 가설을 세웠습니다. 같은 가중치에서 출발해 한쪽에만 착지 전후의 발 위치와 속도에 대한 보상을 더해 학습하고 MuJoCo에서 비교했습니다.

| 안무 8.87~11.53초 구간 | 착지 보상 없음 | 착지 보상 추가 |
| :--- | ---: | ---: |
| 착지 시점에 가중치를 둔 발의 수평 위치 오차 (RMSE) | 100.5 mm | **43.1 mm** |
| 착지 300 ms 후 몸통 롤·피치 오차 | **15.8°** | 18.0° |
| 이후 0.8초 동안 계획과 맞지 않은 추가 착지 (보정 스텝의 간접 지표) | **1.3회** | 2.0회 |

**발은 목표에 더 가까워졌지만 균형은 나아지지 않았습니다.** 그래서 발 위치만으로 정책을 고르지 않았습니다. 학습 시드 하나로 세 방향에서 재생한 평균이고, 아래 두 지표는 같은 왼발 착지 한 번을 본 값입니다. 일반적인 결론을 내리기에는 부족합니다.

### 로봇에 내장된 컴퓨터에서 실행하기

제어 계산은 매번 **20 ms** 안에 끝나야 합니다. SONIC 공식 배포는 JetPack 6용이지만 팀의 G1은 JetPack 5를 써서, 팀에서 ONNX Runtime 기반 모션 플레이어를 만들었습니다. 저는 느린 보행 플래너를 GPU에 두고 트래커는 CPU에 남겼습니다.

- **플래너를 GPU로 이전** — 평균 추론 시간이 **114.6에서 48.3 ms**로 줄었습니다. 설정별로 약 30초 동안 마감을 놓친 횟수는 1,498회 중 15회에서 1,501회 중 0회가 됐습니다.
- **30분 연속 시험** — 모터 명령을 끈 상태에서 제어 주기 **90,251회 중 1회**만 마감을 놓쳤습니다.
- **SuperMimic** — 이후 추가한 SuperMimic은 CPU에서 100회 추론한 평균이 **2.32 ms**였습니다.
- **실물 시험** — 갠트리로 지지한 G1이 SONIC에서 Supersonic 안무로 진입해 약 40초 동안 재생한 뒤 SONIC으로 복귀했습니다. 몸을 낮춘 구간에서는 발목이 불안정했고, 이 관찰이 위의 착지 실험으로 이어졌습니다. 모터를 켠 장시간 시험은 아직 하지 않았습니다.

### 왜 MuJoCo에서 계속 넘어졌을까?

제어기는 실제 시간에 맞춰 50 Hz로 돌았지만 시뮬레이터의 물리 시간은 느려지거나 멈췄습니다. 그래서 정책이 받는 상태와 시간 간격이 어긋났습니다. 화면 갱신 문제만으로도 물리 시간이 실제의 약 **0.4배**로 느려졌습니다.

| 원인 | 수정 | 전 → 후 |
| :--- | :--- | :--- |
| 화면을 갱신할 때마다 모델 전체를 복사 | 상태만 복사 | 호출당 11 → 0.15 ms |
| 물리 루프가 창 그리기를 대기 | 화면 갱신을 별도 스레드로 분리 | 창 그리기를 일부러 막았을 때 최대 정지 60 → 14 ms |
| Python의 로봇 메시지 변환이 느림 | 메시지 바이트를 직접 읽고 쓰기 | 스텝당 2.9 → 0.13 ms |

*노트북 한 대에서 원인을 찾으려고 잰 값이며 반복 횟수는 기록에 없습니다. 수정 전후로 넘어진 횟수를 비교한 기록도 없어, 시간 지연이 유일한 원인인지는 알 수 없습니다.*
