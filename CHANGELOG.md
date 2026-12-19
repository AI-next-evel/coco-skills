# 변경 이력 / Changelog

이 프로젝트의 주요 변경 사항을 기록합니다. 형식은 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/)를 따르고, 버전은 [유의적 버전](https://semver.org/lang/ko/)을 따릅니다.

All notable changes to this project are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and versioning follows [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-12-20

### 추가 / Added

- **video-beat-music** 스킬 첫 공개: 춤·댄스 챌린지 영상의 동작 박자를 분석해 BPM에 맞는 배경음악을 작곡(ACE-Step)하고 비트를 정렬해 입히는 절차.
  - `video-beat-music/SKILL.md` — 전체 절차 문서
  - `video-beat-music/scripts/beat_analyze.py` — 프레임 움직임 자기상관으로 BPM 후보를 추정하는 분석 스크립트
- README(한국어+영어), MIT 라이선스, 기여 안내, 사용 예시 문서.
