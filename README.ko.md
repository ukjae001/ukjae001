# 강재욱 · Jae Wook Kang

서울대학교 전기·정보공학부 · [SHAPE](https://www.snu-shape.com/about) · [English](https://github.com/ukjae001/ukjae001/blob/main/README.md)

**3차원 인식과 로봇 학습**을 공부합니다. SHAPE에서 손목 카메라 영상으로 물체를 집는 데 필요한 3차원 좌표를 구하고, 학습한 동작 정책을 실물 Unitree G1에서 검증합니다.

| 주요 프로젝트 | 직접 맡은 일 |
| :--- | :--- |
| **[Humanoid Challenge · Perception](https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md#한국어)** | 부품별 YOLO 검출기를 [ROS 2 노드 하나로 통합](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444)했습니다. 같은 프레임에서 여러 파지 후보를 평가할 때 [RGB-D 투영 결과](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_2d_to_pcd_wrist/perception_2d_to_pcd_wrist/wrist_task_grasp_planner_node.py#L849-L914)를 재사용하도록 구현했습니다. |
| **[G1 Sim2Real](https://github.com/ukjae001/g1_sim2real)** | 학습한 정책을 검증하는 [Docker·MuJoCo 환경](https://github.com/ukjae001/g1_sim2real/commit/ad846354cbbec2f2785ce39f30f80efac75559cc)을 구성했습니다. 보행에서 전신 동작으로 넘어갔다가 다시 걷도록 [정책 전환 로직](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어)을 구현했습니다. |
| **[SO-101 Reinforcement Learning](https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md#한국어)** | 로봇팔 실습 환경 설정과 강화학습 교재 제작을 맡았습니다. PPO로 목표 도달 정책을 학습하고 도메인 랜덤화로 평가하는 실습을 구성했습니다. |

## 실물 G1 시연

| [SuperMimic · 전신 동작 추종](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어) | [SONIC · 양팔 원격조작](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#한국어) |
| :---: | :---: |
| ![실물 G1의 전신 동작](https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-supermimic.webp) | ![사람의 양팔 움직임을 따라 하는 G1](https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-teleop-masked.webp) |

### Unitree G1 · 시뮬레이션부터 현장 시연까지

29자유도 G1에 맞춰 **SuperMimic** 정책을 추가 학습하고 기체 내 Jetson에 배포했습니다. 휴머노이드 AI 센터 개소식에서 실물 G1의 전신 동작을 시연했습니다.

- **온보드 추론** — 동작 계획은 GPU에, 동작 추종은 CPU에 배치했습니다. 모터 명령을 끈 상태에서 제어 주기를 측정한 결과 **2,199회 모두 20 ms 이내**에 계산을 마쳤습니다.
- **착지 후 균형** — MuJoCo에서 두 정책을 비교하니 발을 목표에 더 가깝게 디딘 쪽이 착지 후 몸통 각도 오차는 더 컸습니다. 이 결과를 바탕으로 착지 위치와 자세 회복을 구분해 평가했습니다. [실험 기록과 Python 예제](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어)

### G1 AirPods · 스마트폰 세 대로 양팔을 움직일 수 있을까?

iPhone의 ARKit 위치를 로봇 손목의 목표 좌표로 변환하는 기능을 시범 구현했습니다. 관절이 가동 범위 끝에 도달했을 때 복귀 속도를 제한하도록 역기구학 알고리즘도 수정했습니다. [손목 좌표 변환 예제](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#python)

별도의 팀 실험에서는 **스마트폰 세 대의 관성 센서**와 IMUCoCo, SONIC을 사용해 낙상 방지 장치로 지지한 G1의 양팔을 조작했습니다. 마지막 실험은 약 **2분 50초** 동안 진행됐습니다. [추정 자세와 목표 동작 다시 보기](https://sesepark.github.io/smartphone-g1-teleop/) · [실험 기록](https://github.com/sesepark/smartphone-g1-teleop)

**[Hand-Held Smartphone Teleoperation of a G1 Humanoid Upper Body](https://github.com/sesepark/smartphone-g1-teleop/blob/main/paper/KRoC2027_handheld_smartphone_G1_teleoperation.pdf)**  
Sanghyun An, **Jae Wook Kang**, Sehwan Park · KRoC 2027 투고

## 관심 연구 주제

로봇 손가락이 카메라 시야를 가릴 때 물체가 미끄러지기 시작하는 순간을 어떻게 감지할 수 있을까요? RGB-D 비전과 촉각·온도 센서을 결합한 정밀 조작, 센서와 디스플레이를 위한 신축성 전자소자에 관심이 있습니다.
