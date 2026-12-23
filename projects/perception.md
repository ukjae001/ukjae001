# Humanoid Challenge · RGB-D perception for grasping

[Profile](../README.md) · [한국어](#한국어) · [Team repository](https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final)

[Team mission and competition photos](https://github.com/sesepark/ai-worker-humanoid-challenge)

![Competition floor, from the AI Worker team repository](https://raw.githubusercontent.com/sesepark/ai-worker-humanoid-challenge/main/docs/images/competition-floor.jpg)

### What changes when the grasp candidate changes?

Suppose the wrist camera sees two parts in one frame. Each part occupies different pixels, but the geometry relating those pixels to the depth image is the same. I changed the ROS 2 grasp planner so it can reuse that geometry when evaluating the next candidate.

| Stage | What I implemented |
| :--- | :--- |
| Detect parts | Replaced separate detector implementations with a [configurable YOLO node](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/93a5fbc40f608f727eba7e6d777ad058b2665444/src/perception_part_detector/perception_part_detector/detector_node.py#L22-L63). Each part can use its own weights and class settings. |
| Match depth to color | [Cached the 3D points and projected pixels](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_2d_to_pcd_wrist/perception_2d_to_pcd_wrist/wrist_task_grasp_planner_node.py#L849-L914) on the RGB-D frame. The planner back-projects valid depth samples into 3D, transforms them into the color camera frame and projects them onto the RGB image. |
| Reuse the result | A second candidate in the same frame can look up those points. A new frame, changed calibration or different depth filtering requires a fresh projection. |

**Why the cache belongs to the frame.** A wrist camera moves with the arm. Even with unchanged calibration, a pixel can correspond to a different physical point in the next frame. Keeping the projection with the frame limits reuse to the observation that produced it.

[Detector integration commit](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444) · [Projection and replay tools commit](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/fcbca7b31a52884410d0d9b167d7ffa03786c6df)

## 한국어

[프로필](../README.ko.md) · [팀 저장소](https://github.com/hublemon/Humanoid-Challenge-Perception/tree/real-final)

### 한 화면에 부품이 두 개라면 어떤 계산을 공유할 수 있을까?

손목 카메라에 부품이 두 개 잡히면 각 부품이 차지하는 픽셀은 다릅니다. 하지만 깊이 영상의 각 점이 컬러 영상의 어디에 대응하는지는 한 번만 계산해도 됩니다. 이 점을 이용해 ROS 2 파지 계획 노드에서 후보별로 반복하던 계산을 줄였습니다.

| 단계 | 직접 구현한 내용 |
| :--- | :--- |
| 부품 검출 | 부품별 검출 코드를 [공통 YOLO 노드](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/93a5fbc40f608f727eba7e6d777ad058b2665444/src/perception_part_detector/perception_part_detector/detector_node.py#L22-L63)로 통합했습니다. 가중치와 클래스는 부품별 설정에서 지정합니다. |
| 깊이와 컬러 영상 정렬 | 유효한 깊이값을 3차원 점으로 복원하고 컬러 카메라 좌표계로 변환한 뒤 RGB 영상에 투영합니다. [3차원 점과 대응 픽셀](https://github.com/hublemon/Humanoid-Challenge-Perception/blob/fcbca7b31a52884410d0d9b167d7ffa03786c6df/src/perception_2d_to_pcd_wrist/perception_2d_to_pcd_wrist/wrist_task_grasp_planner_node.py#L849-L914)을 해당 프레임에 저장하도록 했습니다. |
| 결과 재사용 | 같은 프레임의 다음 파지 후보는 저장한 결과를 읽습니다. 프레임이나 카메라 보정값, 깊이 필터 조건이 바뀌면 다시 계산합니다. |

**프레임마다 따로 저장한 이유** — 로봇팔이 움직이면 손목 카메라의 시점도 바뀝니다. 보정값이 같아도 다음 프레임의 같은 픽셀이 다른 공간을 가리킬 수 있어, 각 관측에서 계산한 결과를 그 프레임 안에서만 사용했습니다.

[검출기 통합 커밋](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/93a5fbc40f608f727eba7e6d777ad058b2665444) · [투영 최적화와 영상 재생 도구 커밋](https://github.com/hublemon/Humanoid-Challenge-Perception/commit/fcbca7b31a52884410d0d9b167d7ffa03786c6df)
