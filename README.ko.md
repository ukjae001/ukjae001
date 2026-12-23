# 강재욱 · Jae Wook Kang

서울대학교 전기·정보공학부 · [SHAPE](https://www.snu-shape.com/about) · [English](https://github.com/ukjae001/ukjae001/blob/main/README.md)

**휴머노이드 제어와 로봇 인식**을 공부합니다. SHAPE에서 전신 동작 정책을 학습해 Unitree G1의 온보드 컴퓨터에 배포하고, 일상에서 쓰는 기기로 로봇을 조작하는 방법을 연구하고 있습니다.

| SuperMimic · 전신 동작 추종 | SONIC · 양팔 원격조작 실험 |
| :---: | :---: |
| ![실물 G1의 전신 동작](https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-supermimic.webp) | ![사람의 양팔 움직임을 따라 하는 G1](https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-teleop-masked.webp) |

## Unitree G1 · Isaac Lab 학습부터 실물 제어까지

Isaac Lab에서 **SuperMimic** 정책을 추가 학습하고 29자유도 실물 G1에 배포했습니다. 휴머노이드 AI 센터 개소식에서 이 시스템으로 짧은 시연을 진행했습니다.

- **정책 전환** — SONIC, BeyondMimic, SuperMimic, SuperSONIC 사이의 전환을 관리하는 유한 상태 기계(FSM)를 구현했습니다.
- **무선 운용** — G1 내부의 Jetson에서 ONNX Runtime으로 추론하도록 구성했습니다. GPU에는 기구학적 동작 계획을, CPU에는 SONIC 인코더·디코더와 SuperMimic 정책 추론을 배치했습니다.
- **실행 시간** — Jetson에서 SuperMimic의 평균 추론 시간은 **2.32 ms**였습니다. 모터를 구동하기 전 별도로 진행한 동시 추론 시험에서는 **2,199회 모두** 20 ms 안에 계산을 마쳤습니다.

[정책 전환 설계와 Python 예제](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어) · [MuJoCo·Docker 실행 환경](https://github.com/ukjae001/g1_sim2real)

## G1 AirPods · 스마트폰과 AirPods를 활용한 모션 캡처

소수의 관성 센서로 사람의 팔 움직임을 어디까지 복원할 수 있을까요? 팀에서 스마트폰과 AirPods를 입력 장치로 활용하는 방법을 탐구했습니다. 저는 스마트폰 움직임을 로봇의 손목 목표 위치로 변환하고, 팔이 관절 한계에 도달하면 속도를 제한하면서 벗어나도록 역기구학 코드를 개선했습니다.

**스마트폰 3대**를 사용한 팀 실험에서는 IMUCoCo의 자세 추정 결과를 SONIC에 연결해 낙상 방지 장치로 지지한 실물 G1의 양팔을 실시간으로 제어했습니다. 약 **2분 50초** 동안 연속으로 동작을 추종했습니다. 손의 방향만으로 팔꿈치 위치를 추정할 때 생기는 모호성과 입력이 끊길 때의 동작을 개선하고 있습니다.

**KRoC 2027 논문 투고 완료**

[손목 목표 변환과 Python 예제](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#한국어) · [팀 논문 및 실험 로그](https://github.com/sesepark/smartphone-g1-teleop) · [실험 리플레이](https://sesepark.github.io/smartphone-g1-teleop/)

## 로봇 인식과 교육

| 프로젝트 | 직접 맡은 일 |
| :--- | :--- |
| **[Humanoid Challenge · Perception](https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final)** | 부품별 YOLO 검출기를 [ROS 2 공통 노드](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444)로 통합했습니다. 손목 카메라의 같은 프레임에서 여러 파지 후보를 평가할 때 [RGB-D 영상에서 얻은 3D 점과 투영 좌표](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_2d_to_pcd_wrist/perception_2d_to_pcd_wrist/wrist_task_grasp_planner_node.py#L849-L914)를 재사용하도록 구현했습니다. |
| **[SO-101 Reinforcement Learning](https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md#한국어)** | 로봇팔 교육에서 강화학습과 환경 설정을 담당했습니다. PPO로 목표 지점에 도달하는 과제와 도메인 랜덤화로 물리 조건을 바꿔 정책을 평가하는 실습 자료를 만들었습니다. |

## 관심 연구

손가락에 가려진 물체가 미끄러지기 시작하는 순간을 로봇은 어떻게 알아챌 수 있을까요? RGB-D 영상에 촉각과 열 신호를 결합하는 정밀조작 연구와 센서·디스플레이에 쓰이는 신축성 전자소자에 관심이 있습니다.
