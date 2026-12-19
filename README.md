# coco-skills

AI 비서 코코(Coco)가 사용하는 커스텀 스킬 모음입니다. 각 스킬은 에이전트가 특정 작업을 수행할 때 따르는 절차와 도구를 담고 있습니다.

A collection of custom skills used by Coco, an AI assistant. Each skill contains the procedure and tools an agent follows for a specific task.

## 스킬 목록 / Skills

### video-beat-music

춤·댄스 챌린지 영상의 동작 박자를 분석해, 그 박자에 맞는 배경음악을 작곡하고 비트를 정렬해 입히는 스킬입니다. 쇼츠·릴스 BGM 작업에 사용합니다.

Analyzes the movement beat of a dance video, composes background music matched to that beat, and aligns the music to the choreography. Built for Shorts/Reels BGM work.

**절차 / Workflow**

1. **박자 분석 (Beat analysis)** — `video-beat-music/scripts/beat_analyze.py`가 프레임 움직임의 주기를 자기상관(autocorrelation)으로 분석해 BPM 후보를 추정합니다.
2. **작곡 (Compose)** — 추정 BPM에 맞춰 ACE-Step으로 나이트클럽 EDM 스타일의 인스트루멘털 트랙을 새로 작곡합니다. 기존 곡 재사용으로 인한 저작권 클레임을 피하기 위해서입니다.
3. **정렬 (Align)** — 음악 비트 위치와 춤 동작 피크를 맞춰 오프셋을 조정하고, BPM이 어긋나면 rubberband tempo로 미세 조정합니다.
4. **믹스 (Mix)** — 해설이 있으면 BGM 볼륨을 낮추고 끝 페이드아웃을 적용합니다.

**사용법 / Usage**

```bash
pip install numpy Pillow   # ffmpeg 필요 / ffmpeg required
python3 video-beat-music/scripts/beat_analyze.py <video.mp4>
# 출력 예: video.mp4 [(1234.5, 120), (987.6, 150), (654.3, 100)]
```

자세한 절차는 [`video-beat-music/SKILL.md`](video-beat-music/SKILL.md)를 참고하세요.

See [`video-beat-music/SKILL.md`](video-beat-music/SKILL.md) for the full procedure.

## 예시 / Examples

실제 사용 흐름은 [`video-beat-music/examples/usage.md`](video-beat-music/examples/usage.md)를 참고하세요.

See [`video-beat-music/examples/usage.md`](video-beat-music/examples/usage.md) for an end-to-end example.

## 기여 / Contributing

기여 방법은 [`CONTRIBUTING.md`](CONTRIBUTING.md)를 참고하세요. 버그 신고와 기능 제안은 [이슈](https://github.com/AI-next-evel/coco-skills/issues)로 남겨주세요.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for how to contribute. Bug reports and feature requests are welcome via [Issues](https://github.com/AI-next-evel/coco-skills/issues).

## 변경 이력 / Changelog

[`CHANGELOG.md`](CHANGELOG.md)를 참고하세요. See [`CHANGELOG.md`](CHANGELOG.md).

## 라이선스 / License

MIT — 자세한 내용은 [`LICENSE`](LICENSE)를 참고하세요. See [`LICENSE`](LICENSE).
