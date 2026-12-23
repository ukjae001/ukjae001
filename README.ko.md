# 강재욱 · Jae Wook Kang

서울대학교 휴머노이드 동아리 [SHAPE](https://www.snu-shape.com/about) &nbsp; / &nbsp; [English](https://github.com/ukjae001/ukjae001/blob/main/README.md)

**RGB-D 기반 3차원 인식과 로봇 제어**를 공부하고 있습니다. 손목 카메라로 조립 부품의 위치를 추정하고, 시뮬레이션에서 학습한 동작을 실물 로봇에 옮겨 검증해 왔습니다.

## 주요 프로젝트

| 프로젝트 | 직접 맡은 일 |
| :--- | :--- |
| **[Humanoid Challenge · Perception](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/fcbca7b31a52884410d0d9b167d7ffa03786c6df)** | 부품별 YOLO 검출기를 [ROS 2 공통 노드](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444)로 통합했습니다. 손목 카메라의 같은 프레임에서 여러 파지 후보를 평가할 때 [RGB-D 영상에서 얻은 3D 점과 투영 좌표](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_2d_to_pcd_wrist/perception_2d_to_pcd_wrist/wrist_task_grasp_planner_node.py#L849-L914)를 재사용하도록 구현했습니다. |
| **[G1 Sim2Real](https://github.com/ukjae001/g1_sim2real)** | 29자유도 휴머노이드의 강화학습 정책을 ONNX로 실행하기 위해 [Docker·MuJoCo 배포 환경](https://github.com/ukjae001/g1_sim2real/commit/ad846354cbbec2f2785ce39f30f80efac75559cc)을 정리했습니다. 이후 SONIC으로 실물 G1을 조작하며 낙상 방지 장치 아래에서 보행과 전신 동작 간 전환을 시험했습니다. |
| **[SO-101 Reinforcement Learning](https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md#한국어)** | 로봇팔 교육에서 강화학습과 환경 설정을 담당했습니다. PPO로 목표 지점에 도달하는 과제와 도메인 랜덤화로 물리 조건을 바꿔 정책을 평가하는 실습 자료를 만들었습니다. |

## Unitree G1 동작 추종 실험

**SONIC · SuperMimic**  
실물 G1이 몸을 낮추던 중 발목부터 균형이 무너지는 장면을 관찰했습니다. 발을 정확히 내디디는지와 착지 후 몸통이 회복되는지를 따로 평가하자고 제안했습니다. MuJoCo 비교에서 발 위치 오차가 줄어든 후보가 오히려 착지 후 몸통 각도에서 더 큰 오차를 보였습니다.

**G1 Airpots · 스마트폰과 AirPods를 활용한 모션 캡처**  
휴대폰의 움직임을 손목 목표 위치로 변환하고, 팔이 관절 한계에 걸렸을 때 제한된 속도로 벗어나도록 역기구학 코드를 개선했습니다. iPhone 한 대를 사용한 팀 실험에서는 센서가 일정하게 측정해도 무선 수신에는 공백이 생기는 현상을 기록했습니다.

## 관심 연구

손끝이 목표 위치에 도달한 뒤, 로봇은 물체가 안정적으로 잡혔는지 어떻게 알 수 있을까요? 비전으로 추정한 위치에 촉각과 열 신호를 더해 접촉 상태와 파지 안정성을 판단하는 연구에 관심이 있습니다.

[**G1 Sequence Controller**](https://github.com/ukjae001/controller) &nbsp; · &nbsp; C++ 상태 전환과 YAML 동작 순서 설정
