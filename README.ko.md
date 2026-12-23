# 강재욱 · Jae Wook Kang

서울대학교 전기·정보공학부 · [SHAPE](https://www.snu-shape.com/about) · [English](https://github.com/ukjae001/ukjae001/blob/main/README.md)

학습한 동작을 실물 휴머노이드 Unitree G1에서 실행하는 연구를 합니다. **모션 트래킹**, **원격조작**, 물체를 집기 위한 **3차원 인식**을 다루며, 서울대 휴머노이드 로봇 동아리 SHAPE에서 강화학습 교육을 맡고 있습니다.

### <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어">범용 모션 트래킹 · Unitree G1</a>

<a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-supermimic.webp" align="left" width="32%" alt="실물 G1의 SuperMimic 동작 추종"></a>

정책 하나로 여러 동작을 따라갈 수 있지만, 어려운 동작에는 전용 정책이 필요합니다. 범용 트래커 <strong>SONIC</strong>으로 걷다가 동작 전용 정책(<strong>SuperMimic</strong>·BeyondMimic)으로 전환하고 다시 보행으로 돌아오는 상태 기계를 구현했습니다. SuperMimic을 추가 학습해, 갠트리로 지지한 G1에서 로봇 내장 컴퓨터만으로 춤을 실행했습니다.

<strong>초기 결과</strong> · 학습 시드 하나로 한 시뮬레이션에서 발 위치 오차를 57% 줄여도 균형은 나아지지 않았습니다.

<sub><a href="https://github.com/ukjae001/g1_sim2real">이전 Sim2Real 작업</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어">실험과 맡은 역할</a></sub>

<br clear="all">

### <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#한국어">G1 AirPods · 스마트폰 원격조작</a>

<a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#한국어"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-teleop-masked.webp" align="left" width="32%" alt="SONIC 양팔 원격조작 프로토타입"></a>

모션캡처 슈트 대신 스마트폰으로 어디까지 조작할 수 있을까요? 한쪽 팔 시제품에서 iPhone의 위치를 로봇 손목의 목표로 바꾸고, 팔이 관절 한계에 걸려 멈추는 문제를 고쳤습니다. 갠트리로 지지한 G1의 양팔을 팀이 <strong>스마트폰 세 대</strong>로 조작한 시험에도 이 수정을 적용했습니다.

<strong>성과</strong> · 공저 논문을 KRoC 2027에 투고했습니다.

<sub><a href="https://sesepark.github.io/smartphone-g1-teleop/">실험 다시 보기</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#내가-기여한-부분">맡은 역할과 코드</a> · <a href="https://github.com/sesepark/smartphone-g1-teleop">KRoC 2027 투고</a></sub>

<br clear="all">

### <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md#한국어">휴머노이드 챌린지 · RGB-D 물체 인식</a>

<a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md#한국어"><img src="https://raw.githubusercontent.com/sesepark/ai-worker-humanoid-challenge/main/docs/images/competition-floor.jpg" align="left" width="32%" alt="대회 현장 · @sesepark"></a>

로봇이 작은 부품을 찾아 집는 대회입니다. 부품별 검출기를 <strong>ROS 2 노드 하나</strong>로 통합하고 3차원 파지 코드에서 반복되던 계산을 줄였습니다. 검출 신뢰도가 낮았던 원인이 뒤바뀐 색상 채널이라는 것도 찾았습니다.

<strong>코드</strong> · 팀 저장소에 공개돼 있습니다.

<sub><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md#내가-기여한-부분">맡은 역할</a> · <a href="https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final">인식 코드</a> · <a href="https://github.com/sesepark/ai-worker-humanoid-challenge">팀 미션과 현장 사진</a> · 사진: @sesepark</sub>

<br clear="all">

### <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md#한국어">SHAPE 강화학습 교육 · SO-101 로봇팔</a>

<a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md#한국어"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/so101-reach.webp" align="left" width="32%" alt="목표점 8개 추종 · 2배속"></a>

휴머노이드 로봇 동아리 SHAPE의 신입 부원을 위해 <strong>강화학습 교재</strong>를 작성했습니다. 학생들은 시뮬레이션에서 로봇팔을 학습시키고 정책을 내보낸 뒤, 실물에서 목표를 놓치는 이유를 찾아봅니다.

<strong>자료</strong> · LeRobot 배포 코드 일부와 로봇 없이 실행할 수 있는 예제를 담았습니다.

<sub><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md#한국어">교육 과정</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101/bridge.py">LeRobot 코드</a></sub>

<br clear="all">

## 연구

**[Hand-Held Smartphone Teleoperation of a G1 Humanoid Upper Body](https://github.com/sesepark/smartphone-g1-teleop/blob/main/paper/KRoC2027_handheld_smartphone_G1_teleoperation.pdf)**  
Sanghyun An, **Jae Wook Kang**, Sehwan Park · 한국로봇종합학술대회(KRoC) 2027 투고

**발을 정확히 디디면 균형도 좋아질까?** 실물 G1이 안무 중 몸을 낮출 때 발목이 무너지는 것을 보고 세운 질문입니다. 발의 정확도와 균형 회복을 따로 평가하자고 제안했습니다. 팀에서 물리 시뮬레이터 MuJoCo로 시험한 결과, 정확한 착지에 보상을 준 정책은 발 위치 오차는 **100.5에서 43.1 mm**로 줄었지만, 착지 후 몸통 오차는 **15.8°에서 18.0°**로 커졌습니다. 학습 시드 하나의 결과라 결론을 내리기는 이르지만, [두 지표를 함께 봐야 하는 이유](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#발을-정확히-디디면-균형도-좋아질까)를 보여줍니다.

**로봇 안에서 제때 계산할 수 있을까?** 로봇에 내장된 Jetson 컴퓨터의 GPU에 동작 계획을, CPU에 동작 추종을 배치했습니다. 모터 명령을 끈 세 차례 시험에서 **제어 주기 2,199회 모두 20 ms 안에** 계산을 마쳤고, 별도의 30분 시험에서는 90,251회 중 1회만 놓쳤습니다. MuJoCo에서 로봇이 계속 넘어지던 문제는 물리 시간이 느려지거나 멈춘 탓임을 확인하고 [지연 원인 네 가지를 고쳤습니다](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#왜-mujoco에서-계속-넘어졌을까).

**앞으로 연구하고 싶은 것** — 로봇 손가락이 카메라 시야를 가릴 때 물체가 미끄러지기 시작하는 순간을 어떻게 감지할 수 있을까요? RGB-D 비전과 촉각·온도 센서를 결합한 정밀 조작, 센서와 디스플레이를 위한 신축성 전자소자에 관심이 있습니다.
