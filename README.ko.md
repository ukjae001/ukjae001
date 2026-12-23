# 강재욱 · Jae Wook Kang

서울대학교 전기·정보공학부 · [SHAPE](https://www.snu-shape.com/about) · [English](https://github.com/ukjae001/ukjae001/blob/main/README.md)

학습한 동작을 실물 휴머노이드 Unitree G1에서 실행하는 연구를 합니다. **모션 트래킹**, **원격조작**, 물체를 집기 위한 **3차원 인식**을 다루며, 서울대 휴머노이드 로봇 동아리 SHAPE에서 강화학습 교육을 맡고 있습니다.

<table>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-supermimic.webp" width="260" alt="실물 G1의 SuperMimic 동작 추종"></a><br><sub>실물 G1의 SuperMimic 동작 추종</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어">범용 모션 트래킹 · Unitree G1</a></strong><br>
정책 하나로 여러 동작을 따라갈 수 있지만, 어려운 동작에는 전용 정책이 필요합니다. 범용 트래커 <strong>SONIC</strong>으로 걷다가 <strong>SuperMimic</strong>·BeyondMimic 동작으로 전환하고 다시 보행으로 돌아오는 상태 기계를 구현했습니다. SuperMimic을 추가 학습해 로봇에 내장된 컴퓨터에서 실행했습니다.<br>
<strong>발견</strong> · 시뮬레이션에서 발 위치 오차를 57% 줄여도 균형은 나아지지 않았습니다.<br>
<sub><a href="https://github.com/ukjae001/g1_sim2real">G1 Sim2Real</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#한국어">실험과 맡은 역할</a></sub></td>
</tr>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#한국어"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/g1-teleop-masked.webp" width="260" alt="SONIC 양팔 원격조작 프로토타입"></a><br><sub>SONIC 양팔 원격조작 프로토타입</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#한국어">G1 AirPods · 스마트폰 원격조작</a></strong><br>
스마트폰으로 모션캡처 슈트를 대신할 수 있을까요? iPhone의 움직임을 로봇 손목의 목표 위치로 바꾸고, 팔이 관절 한계에 걸려 멈추는 문제를 고쳤습니다. 이후 팀에서 <strong>스마트폰 세 대</strong>로, 지지 장치에 연결한 G1의 양팔을 조작했습니다.<br>
<strong>성과</strong> · 공저 논문을 KRoC 2027에 투고했습니다.<br>
<sub><a href="https://sesepark.github.io/smartphone-g1-teleop/">실험 다시 보기</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/g1-arm-teleoperation.md#내가-기여한-부분">맡은 역할과 코드</a> · <a href="https://github.com/sesepark/smartphone-g1-teleop">KRoC 2027 투고</a></sub></td>
</tr>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md#한국어"><img src="https://raw.githubusercontent.com/sesepark/ai-worker-humanoid-challenge/main/docs/images/competition-floor.jpg" width="260" alt="대회 현장 · @sesepark"></a><br><sub>대회 현장 · @sesepark</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md#한국어">휴머노이드 챌린지 · RGB-D 물체 인식</a></strong><br>
로봇이 작은 부품을 찾아 집는 대회입니다. 부품별 검출기를 <strong>ROS 2 노드 하나</strong>로 통합하고 파지 계획에서 반복되던 3차원 계산을 줄였습니다. 검출 신뢰도가 낮았던 원인이 뒤바뀐 색상 채널이라는 것도 찾았습니다.<br>
<strong>코드</strong> · 팀 저장소에 공개돼 있습니다.<br>
<sub><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/perception.md#내가-기여한-부분">맡은 역할</a> · <a href="https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final">인식 코드</a> · <a href="https://github.com/sesepark/ai-worker-humanoid-challenge">팀 미션과 현장 사진</a></sub></td>
</tr>
<tr>
<td width="33%" align="center"><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md#한국어"><img src="https://raw.githubusercontent.com/ukjae001/ukjae001/main/assets/so101-reach.gif" width="260" alt="목표점 8개 추종 · 2배속"></a><br><sub>목표점 8개 추종 · 2배속</sub></td>
<td width="67%"><strong><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md#한국어">SHAPE 강화학습 교육 · SO-101 로봇팔</a></strong><br>
휴머노이드 로봇 동아리 SHAPE의 준회원을 위해 <strong>강화학습 교재</strong>를 작성했습니다. 시뮬레이션에서 로봇팔을 학습시키고 정책을 내보낸 뒤, 실물에서 목표를 놓치는 이유를 찾아봅니다.<br>
<strong>자료</strong> · LeRobot 배포 코드와 로봇 없이 실행할 수 있는 예제를 담았습니다.<br>
<sub><a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101.md#한국어">실습 설계</a> · <a href="https://github.com/ukjae001/ukjae001/blob/main/projects/so101/bridge.py">LeRobot 코드</a></sub></td>
</tr>
</table>

## 연구

**[Hand-Held Smartphone Teleoperation of a G1 Humanoid Upper Body](https://github.com/sesepark/smartphone-g1-teleop/blob/main/paper/KRoC2027_handheld_smartphone_G1_teleoperation.pdf)**  
Sanghyun An, **Jae Wook Kang**, Sehwan Park · KRoC 2027 투고

**발을 정확히 디디면 균형도 좋아질까?** 실물 G1이 안무 중 몸을 낮출 때 발목이 무너지는 것을 보고 세운 질문입니다. MuJoCo에서 정확한 착지에 보상을 주자 발 위치 오차는 **100.5에서 43.1 mm**로 줄었지만, 착지 후 몸통 오차는 **15.8°에서 18.0°**로 커졌습니다. 학습 시드 하나의 결과라 결론을 내리기는 이르지만, [정확도와 균형 회복을 따로 평가해야 하는 이유](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#발을-정확히-디디면-균형도-좋아질까)를 확인했습니다.

**로봇 안에서 제때 계산할 수 있을까?** Jetson의 GPU에 동작 계획을, CPU에 동작 추종을 배치했습니다. 모터 명령을 끄고 세 차례 측정한 결과 **2,199회 모두 20 ms 이내**에 계산을 마쳤습니다. MuJoCo에서 로봇이 계속 넘어지던 문제는 물리 시간이 밀리는 것이 원인임을 찾아 [물리 루프를 200 Hz로 맞췄습니다](https://github.com/ukjae001/ukjae001/blob/main/projects/g1-policy-switching.md#왜-시뮬레이션에서만-넘어졌을까).

**앞으로 연구하고 싶은 것** — 로봇 손가락이 카메라 시야를 가릴 때 물체가 미끄러지기 시작하는 순간을 어떻게 감지할 수 있을까요? RGB-D 비전과 촉각·온도 센서를 결합한 정밀 조작, 센서와 디스플레이를 위한 신축성 전자소자에 관심이 있습니다.
