# Humanoid Challenge · RGB-D perception for grasping

[Profile](../README.md) · [한국어](#한국어) · [Team repository](https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final) · [Mission and photos](https://github.com/sesepark/ai-worker-humanoid-challenge)

![Competition floor, from the AI Worker team repository](https://raw.githubusercontent.com/sesepark/ai-worker-humanoid-challenge/main/docs/images/competition-floor.jpg)

In the 2026 Humanoid Challenge, our robot had to find parts such as nuts, pipes and bolts, then pick them up. The perception code turns camera images into a 3D position the arm can reach for.

### My contribution

| Problem | What I did |
| :--- | :--- |
| Confidence was low on the live camera | Traced it to a red–blue channel swap before inference. On one test image, [fixing the order](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/ff8d812e65d447e159174d87478c0dda7e0ddd13) raised nut confidence from **0.64 to 0.90** and bolt-hole confidence from **0.32 to 0.79**. |
| Labels flickered between similar parts | Designed a [vote over the last 0.3 s](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/902ce0dabd87d69cb90e836e2c02549034c1d736). A part is reported only if it appears in at least half of those frames, using the class with the highest mean confidence. |
| Parts had separate detector programs | Replaced them with one [configurable ROS 2 detector](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/93a5fbc40f608f727eba7e6d777ad058b2665444/src/perception_part_detector/perception_part_detector/detector_node.py#L22-L63). Each part supplies its own settings and model weights. |
| Processing fell behind the camera | Made the detector work on the newest frame and skip frames that arrive while it is busy. The grasp planner now [stores each frame’s depth projection](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_2d_to_pcd_wrist/perception_2d_to_pcd_wrist/wrist_task_grasp_planner_node.py#L849-L914) and reuses it for later detections from the same frame. |

All four are in the team’s final code. A teammate committed the color and voting changes, and a teammate wrote the original grasp planner. We did not run a controlled comparison of speed, 3D position error or grasp success.

[Detector commit](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444) · [Projection commit](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/fcbca7b31a52884410d0d9b167d7ffa03786c6df)

## 한국어

[프로필](../README.ko.md) · [팀 저장소](https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final) · [팀 미션과 현장 사진](https://github.com/sesepark/ai-worker-humanoid-challenge)

2026 휴머노이드 챌린지에서 로봇은 너트, 파이프, 볼트 같은 부품을 찾아 집어야 했습니다. 인식 코드는 카메라 영상에서 로봇팔이 다가갈 3차원 위치를 계산합니다.

### 내가 기여한 부분

| 문제 | 해결 |
| :--- | :--- |
| 실제 카메라에서 신뢰도가 낮음 | 추론 직전에 빨강과 파랑 채널이 뒤바뀐 것이 원인임을 찾았습니다. 시험 이미지 한 장에서 [순서를 바로잡자](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/ff8d812e65d447e159174d87478c0dda7e0ddd13) 너트의 신뢰도는 **0.64에서 0.90**으로, 볼트 구멍은 **0.32에서 0.79**로 올랐습니다. |
| 비슷한 부품 사이에서 분류가 계속 바뀜 | [최근 0.3초의 결과로 투표하는 방식](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/902ce0dabd87d69cb90e836e2c02549034c1d736)을 설계했습니다. 절반 이상의 프레임에 나타난 부품만 내보내고, 평균 신뢰도가 가장 높은 클래스를 고릅니다. |
| 검출 프로그램이 부품별로 나뉘어 있었음 | 설정만 바꿔 쓰는 [ROS 2 검출 노드](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/93a5fbc40f608f727eba7e6d777ad058b2665444/src/perception_part_detector/perception_part_detector/detector_node.py#L22-L63) 하나로 통합했습니다. 설정과 모델 가중치만 부품별로 지정합니다. |
| 처리가 카메라 속도를 따라가지 못함 | 최신 프레임을 우선 처리하고, 추론 중에 들어온 프레임은 건너뛰게 했습니다. 파지 계획 노드는 [프레임별 깊이 투영 결과를 저장](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_2d_to_pcd_wrist/perception_2d_to_pcd_wrist/wrist_task_grasp_planner_node.py#L849-L914)해 같은 프레임의 다음 검출에서 재사용합니다. |

네 가지 모두 팀의 최종 코드에 들어 있습니다. 색상 수정과 투표 기능은 팀원이 커밋했고, 파지 계획 노드의 원본도 팀원이 작성했습니다. 처리 속도와 3차원 위치 오차, 파지 성공률은 같은 조건에서 비교하지 않았습니다.

[검출기 커밋](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444) · [투영 커밋](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/fcbca7b31a52884410d0d9b167d7ffa03786c6df)
