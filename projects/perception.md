# Humanoid Challenge · RGB-D perception for grasping

[Profile](../README.md) · [한국어](#한국어) · [Team repository](https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final)

[Team mission and competition photos](https://github.com/sesepark/ai-worker-humanoid-challenge)

![Competition floor, from the AI Worker team repository](https://raw.githubusercontent.com/sesepark/ai-worker-humanoid-challenge/main/docs/images/competition-floor.jpg)

In the 2026 Humanoid Challenge, our robot had to find parts such as nuts, pipes and bolts, then pick them up. The perception code turns camera images into a 3D position the arm can reach for.

### My contribution

| Problem | What I did |
| :--- | :--- |
| Parts had separate detector programs | Replaced them with one [configurable ROS 2 detector](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/93a5fbc40f608f727eba7e6d777ad058b2665444/src/perception_part_detector/perception_part_detector/detector_node.py#L22-L63). In that version, nuts, pipes, bolt holes, buttons and other parts differed only in their settings and model weights. |
| The 3D code repeated work that had not changed | Stored the depth projection with its camera frame, and moved steps repeated for every candidate so they run once. |
| Detection fell behind the camera | Made the detector process the newest frame, drop frames that arrive while it is busy and skip debug drawing when nobody is viewing it. |
| Labels flickered between similar parts | Specified a vote over the last **0.3 s**. A part is reported only if it appears in at least half of those frames, using the class with the highest mean confidence. |
| Confidence was low on the live camera | Traced it to a red–blue channel swap before inference. On one test image, fixing the order raised nut confidence from **0.64 to 0.90** and bolt-hole confidence from **0.32 to 0.79**. |
| Testing needed a camera | Added a tool that replays saved images as a ROS 2 camera stream. |

The voting and color fixes entered the repository through a teammate’s commits ([voting](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/902ce0dabd87d69cb90e836e2c02549034c1d736), [color order](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/ff8d812e65d447e159174d87478c0dda7e0ddd13)). The original 3D grasp code was also a teammate’s work, and I optimized it. We did not run a controlled comparison of speed, 3D position error or grasp success, so I make no claim about those.

### What only needs to be computed once?

To find a part in 3D, the code turns each depth reading into a 3D point and works out which color pixel it falls on. That mapping depends on the camera frame. It does not depend on which part is being examined, so I looked for work that could be shared.

| Calculation | Before | After |
| :--- | :--- | :--- |
| Depth-to-color projection in the grasp planner | Once per detection message, even if two messages matched the same camera frame | [Stored with the frame](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_2d_to_pcd_wrist/perception_2d_to_pcd_wrist/wrist_task_grasp_planner_node.py#L849-L914) and reused while calibration and depth filtering stay the same |
| Arm position used to score candidates | Looked up for every candidate | Looked up once per detection message |
| Pixel positions used to find [pipe openings](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_wrist_pipe/perception_wrist_pipe/wrist_pipe_top_centers_node.py) | Rounded and range-checked for every opening | Prepared once per frame |

**Why the cache belongs to the frame.** A wrist camera moves with the arm. Even with unchanged calibration, a pixel can correspond to a different physical point in the next frame. Keeping the projection with the frame limits reuse to the observation that produced it.

[Detector integration commit](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444) · [Projection and replay tools commit](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/fcbca7b31a52884410d0d9b167d7ffa03786c6df)

## 한국어

[프로필](../README.ko.md) · [팀 저장소](https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final)

2026 휴머노이드 챌린지에서 로봇은 너트, 파이프, 볼트 같은 부품을 찾아 집어야 했습니다. 인식 코드는 카메라 영상에서 로봇팔이 다가갈 3차원 위치를 계산합니다.

### 내가 기여한 부분

| 문제 | 해결 |
| :--- | :--- |
| 검출 프로그램이 부품별로 나뉘어 있었음 | 설정만 바꿔 쓰는 [ROS 2 검출 노드](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/93a5fbc40f608f727eba7e6d777ad058b2665444/src/perception_part_detector/perception_part_detector/detector_node.py#L22-L63) 하나로 통합했습니다. 이 버전에서 너트, 파이프, 볼트 구멍, 버튼 등은 설정과 모델 가중치만 달랐습니다. |
| 3차원 처리 코드가 달라지지 않은 값을 다시 계산 | 깊이 투영 결과를 카메라 프레임에 저장하고, 후보마다 반복하던 단계를 한 번만 실행하도록 옮겼습니다. |
| 검출이 카메라 속도를 따라가지 못함 | 최신 프레임을 우선 처리하고, 추론 중에 들어온 프레임은 건너뛰게 했습니다. 보는 사람이 없으면 디버그 영상도 그리지 않습니다. |
| 비슷한 부품 사이에서 분류가 계속 바뀜 | 최근 **0.3초**의 결과로 투표하는 방식을 설계했습니다. 절반 이상의 프레임에 나타난 부품만 내보내고, 평균 신뢰도가 가장 높은 클래스를 고릅니다. |
| 실제 카메라에서 신뢰도가 낮음 | 추론 직전에 빨강과 파랑 채널이 뒤바뀐 것이 원인임을 찾았습니다. 시험 이미지 한 장에서 순서를 바로잡자 너트의 신뢰도는 **0.64에서 0.90**으로, 볼트 구멍은 **0.32에서 0.79**로 올랐습니다. |
| 카메라가 있어야 시험할 수 있음 | 저장한 이미지를 ROS 2 카메라 영상처럼 재생하는 도구를 추가했습니다. |

투표 기능과 색상 수정은 팀원의 커밋으로 저장소에 반영됐습니다([투표](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/902ce0dabd87d69cb90e836e2c02549034c1d736), [색상 순서](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/ff8d812e65d447e159174d87478c0dda7e0ddd13)). 3차원 파지 코드의 원본도 팀원이 작성했고 저는 연산을 최적화했습니다. 처리 속도와 3차원 위치 오차, 파지 성공률은 같은 조건에서 비교하지 않았으므로 개선됐다고 주장하지 않습니다.

### 한 번만 계산해도 되는 것은 무엇일까?

부품의 3차원 위치를 구하려면 깊이값을 3차원 점으로 바꾸고, 각 점이 컬러 영상의 어느 픽셀에 해당하는지 계산해야 합니다. 이 대응 관계는 카메라 프레임에 따라 정해지고 어떤 부품을 살펴보는지와는 무관합니다. 그래서 함께 쓸 수 있는 계산을 찾았습니다.

| 계산 | 변경 전 | 변경 후 |
| :--- | :--- | :--- |
| 파지 계획 노드의 깊이·컬러 투영 | 같은 카메라 프레임을 쓰더라도 검출 메시지마다 계산 | [프레임에 저장](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_2d_to_pcd_wrist/perception_2d_to_pcd_wrist/wrist_task_grasp_planner_node.py#L849-L914)하고 카메라 보정값과 깊이 필터 조건이 같으면 재사용 |
| 후보 점수에 쓰는 로봇팔 위치 | 후보마다 조회 | 검출 메시지마다 한 번 조회 |
| [파이프 입구](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_wrist_pipe/perception_wrist_pipe/wrist_pipe_top_centers_node.py)를 찾을 때 쓰는 픽셀 좌표 | 입구마다 반올림하고 범위를 검사 | 프레임마다 한 번 준비 |

**프레임마다 따로 저장한 이유** — 로봇팔이 움직이면 손목 카메라의 시점도 바뀝니다. 보정값이 같아도 다음 프레임의 같은 픽셀이 다른 공간을 가리킬 수 있어, 각 관측에서 계산한 결과를 그 프레임 안에서만 사용했습니다.

[검출기 통합 커밋](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444) · [투영 최적화와 영상 재생 도구 커밋](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/fcbca7b31a52884410d0d9b167d7ffa03786c6df)
