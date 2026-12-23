# 강재욱 · Jae Wook Kang

서울대학교 전기·정보공학부 · [SHAPE](https://www.snu-shape.com/about) · [English](https://github.com/ukjae001/ukjae001/blob/main/README.md)

실물 Unitree G1의 **전신 동작 정책**을 학습·배포하고, 로봇이 물체를 집는 데 필요한 **3차원 인식** 시스템을 개발합니다.

<table>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-supermimic.webp" width="260" alt="실물 G1의 SuperMimic 동작 추종"></a><br><sub>실물 G1의 SuperMimic 동작 추종</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어">Unitree G1 · 전신 제어와 정책 전환</a></strong><br>
29자유도 G1에 맞춰 <strong>SuperMimic</strong>을 추가 학습하고 기체 내 Jetson에 배포해 휴머노이드 AI 센터 개소식에서 시연했습니다. SONIC 보행에서 SuperMimic 또는 BeyondMimic 동작으로 전환한 뒤 다시 걷도록 유한 상태 머신(FSM)을 구현했습니다.<br>
<sub><a href="https://github.com/ukjae001/g1_sim2real">G1 Sim2Real</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어">제어 주기 측정과 Python 예제</a></sub></td>
</tr>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#한국어"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-teleop-masked.webp" width="260" alt="SONIC 양팔 원격조작 프로토타입"></a><br><sub>SONIC 양팔 원격조작 프로토타입</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#한국어">G1 AirPods · 스마트폰 원격조작</a></strong><br>
iPhone의 ARKit 좌표를 로봇 손목 목표점으로 변환하고 관절 한계에서 복귀하는 속도를 제한했습니다. 별도 팀 실험에서는 <strong>스마트폰 세 대</strong>로 낙상 방지 장치에 연결한 G1의 양팔을 조작했습니다.<br>
<sub><a href="https://sesepark.github.io/smartphone-g1-teleop/">실험 다시 보기</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#python">좌표 변환 코드</a> · <a href="https://github.com/sesepark/smartphone-g1-teleop">KRoC 2027 투고</a></sub></td>
</tr>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md#한국어"><img src="https://raw.githubusercontent.com/sesepark/ai-worker-humanoid-challenge/main/docs/images/competition-floor.jpg" width="260" alt="대회 현장 · @sesepark"></a><br><sub>대회 현장 · @sesepark</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md#한국어">휴머노이드 챌린지 · RGB-D 물체 인식</a></strong><br>
부품을 찾아 트레이에 담는 미션에서 부품별 YOLO 검출기를 <strong>ROS 2 노드 하나</strong>로 통합했습니다. 파지 후보를 비교할 때 같은 프레임의 손목 카메라 3차원 투영 결과를 재사용하도록 구현했습니다.<br>
<sub><a href="https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final">인식 코드</a> · <a href="https://github.com/sesepark/ai-worker-humanoid-challenge">팀 미션과 현장 사진</a></sub></td>
</tr>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md#한국어"><img src="https://raw.githubusercontent.com/shan1343/shape-so101-robot-learning-course/main/images/reach-8-goals.gif" width="260" alt="수업용 시뮬레이션 · @shan1343"></a><br><sub>수업용 시뮬레이션 · @shan1343</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md#한국어">SO-101 · SHAPE 강화학습 교육</a></strong><br>
준회원 실습 환경을 구축하고 <strong>로봇팔 강화학습 교재</strong>를 작성했습니다. PPO로 목표점에 도달하는 정책을 학습한 뒤 물리 조건을 바꿔 성능을 확인하도록 실습을 설계했습니다.<br>
<sub><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md#한국어">실습 설계</a> · <a href="https://github.com/shan1343/shape-so101-robot-learning-course">SHAPE 교과 과정과 시연</a></sub></td>
</tr>
</table>

## 연구

**[Hand-Held Smartphone Teleoperation of a G1 Humanoid Upper Body](https://github.com/sesepark/smartphone-g1-teleop/blob/main/paper/KRoC2027_handheld_smartphone_G1_teleoperation.pdf)**  
Sanghyun An, **Jae Wook Kang**, Sehwan Park · KRoC 2027 투고

**G1 온보드 추론 실험**에서 Jetson의 GPU에 동작 계획을, CPU에 동작 추종을 배치했습니다. 모터 명령을 끄고 세 차례 측정한 결과 **2,199회 모두 20 ms 이내**에 계산을 마쳤습니다.

로봇 손가락이 카메라 시야를 가릴 때 물체가 미끄러지기 시작하는 순간을 어떻게 감지할 수 있을까요? RGB-D 비전과 촉각·온도 센서를 결합한 정밀 조작, 센서와 디스플레이를 위한 신축성 전자소자에 관심이 있습니다.
