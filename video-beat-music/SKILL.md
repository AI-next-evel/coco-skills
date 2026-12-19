---
name: video-beat-music
description: 영상(특히 춤·댄스 챌린지)을 분석해 동작 박자에 맞는 배경음악을 찾거나 작곡(ACE-Step)하고 비트를 정렬해 입힌다. 쇼츠·릴스 BGM 작업 시 사용.
---

# 영상 박자 맞춤 음악

## 원칙
- 춤추는 박자를 분석해서 어울리는 음악을 고른다.
- 댄스 영상은 아이돌 댄스음악 비트 사운드. 비트가 단순하거나 악기가 안 어울리면 안 된다.
- **나이트클럽같이 흥이 나와야 한다.** 클럽 EDM, 페스티벌 드롭, 꽉 찬 사운드.

## 절차
1. **박자 분석**: `scripts/beat_analyze.py <영상>` 실행. 프레임 움직임 주기(자기상관)로 BPM 추정.
   - 원본에 오디오가 있으면 오디오 비트 분석 우선.
2. **작곡**: ACE-Step(acemusic.ai 무료 웹, 구글 로그인) Custom 모드, 가사 비움.
   - 댄스 프롬프트 뼈대: "nightclub EDM dance track instrumental, big room house, festival drop, pumping sidechain bass, layered synths, crowd energy, <BPM> BPM, no vocals"
   - Negative: "vocals, singing, lyrics, acoustic, piano ballad, lo-fi, simple beat"
   - 길이 영상보다 길게(60초), 비트 강한 구간을 골라 쓴다.
3. **정렬**: 음악 비트 위치와 춤 동작 피크를 맞춰 오프셋 조정. BPM이 어긋나면 rubberband tempo로 미세 조정.
4. **믹스**: 해설 있으면 BGM 볼륨 0.15, 끝 페이드아웃. 샘플 먼저 보여주고 승인 후 전체 적용.

## 주의
- 원본 챌린지 음악은 저작권 클레임 가능 — 기본은 작곡으로 간다.
