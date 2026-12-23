"""SO-101 course kit excerpts adapted for offline use. All joint limits in radians."""
import numpy as np

MOTORS = ("shoulder_pan", "shoulder_lift", "elbow_flex", "wrist_flex", "wrist_roll", "gripper")  # sim 관절과 같은 순서

ACTION_SCALE = 0.5


def norm_to_rad(norm: np.ndarray, lo, hi) -> np.ndarray:
    """LeRobot 정규화 값(팔 -100~100, 그리퍼 0~100) → sim 라디안. isaaclab_so101.mapping과 같은 식."""
    frac = np.empty(6, dtype=np.float32)
    frac[:5] = (norm[:5] + 100.0) / 200.0
    frac[5] = norm[5] / 100.0
    return lo + frac * (hi - lo)


def rad_to_norm(rad: np.ndarray, lo, hi) -> np.ndarray:
    frac = (rad - lo) / (hi - lo)
    norm = np.empty(6, dtype=np.float32)
    norm[:5] = frac[:5] * 200.0 - 100.0
    norm[5] = frac[5] * 100.0
    return norm


def make_observation(q, velocity, goal, previous_action, home):
    """관측 24 = 관절 위치 6(home 기준) + 관절 속도 6 + 목표 위치 3 + 목표 방향 4 + 직전 행동 5."""
    no_rotation = [0.0, 0.0, 0.0, 1.0]  # 학습 때 방향은 고정이었다
    obs = np.concatenate([q - home, velocity, goal, no_rotation, previous_action])
    return obs.astype(np.float32)[None]  # (1, 24)


def infer(session, obs):
    input_name, output_name = session.get_inputs()[0].name, session.get_outputs()[0].name
    action = session.run([output_name], {input_name: obs})[0][0]  # 행동 5개 (팔 관절 5개)
    if not np.isfinite(action).all():
        raise RuntimeError("정책 출력에 유효하지 않은 값이 있습니다.")
    return action


def policy_target(action, home, lo, hi):
    """관절 목표 = home + 0.5 × 행동. 한계(lo~hi)를 넘지 않게 자르고, 그리퍼는 home에 둔다.
    실제 팔에서는 reach.py가 lo·hi로 'sim 한계 ∩ 이 팔의 허용 범위'를 넘긴다 (JointReference.policy_bounds)."""
    target = np.array(home, dtype=np.float32, copy=True)
    target[:5] = np.clip(home[:5] + ACTION_SCALE * action, lo[:5], hi[:5])
    return target


def read_follower(robot):
    """LeRobot SO101Follower, use_degrees=False, already connected."""
    obs = robot.get_observation()
    return np.array([obs[f"{m}.pos"] for m in MOTORS], dtype=np.float32)


if __name__ == "__main__":
    # Synthetic values for a round-trip test only. No robot or policy required.
    lo, hi = -np.ones(6), np.ones(6)
    home = np.zeros(6)
    norm = np.array([-40, 10, 0, 60, -20, 50])
    q = norm_to_rad(norm, lo, hi)
    np.testing.assert_allclose(rad_to_norm(q, lo, hi), norm, atol=1e-5)
    obs = make_observation(q, np.zeros(6), [0, -0.22, 0.20], np.zeros(5), home)
    assert obs.shape == (1, 24)
    np.testing.assert_allclose(obs[0, 12:19], [0, -0.22, 0.20, 0, 0, 0, 1])
    action = np.array([3, -3, 0, 1, -1])
    target = policy_target(action, home, lo, hi)
    np.testing.assert_allclose(target, [1, -1, 0, 0.5, -0.5, 0])
    print("Offline checks passed", obs.shape, target)
