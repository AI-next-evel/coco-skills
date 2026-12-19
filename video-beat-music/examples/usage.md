# video-beat-music 사용 예시 / Usage example

춤 챌린지 쇼츠에 박자 맞는 BGM을 입히는 실제 흐름입니다.

An end-to-end flow for fitting beat-matched BGM to a dance-challenge Short.

## 1. 박자 분석 / Analyze the beat

```bash
pip install numpy Pillow   # ffmpeg 필요 / ffmpeg required
python3 video-beat-music/scripts/beat_analyze.py dance.mp4
# 출력 예 / Example output:
# dance.mp4 [(1234.5, 120), (987.6, 150), (654.3, 100)]
```

출력은 (자기상관 점수, BPM 후보) 목록입니다. 점수가 가장 높은 후보를 기본값으로 쓰되, 동작이 큰 구간이 반복되는 영상에서는 2배·절반 BPM 후보도 함께 검토합니다. 원본 영상에 오디오가 있으면 오디오 비트 분석 결과를 우선합니다.

The output lists (autocorrelation score, BPM candidate) pairs. Start with the highest-scoring candidate, but also check double/half-time candidates for highly repetitive choreography. If the source video has audio, prefer audio beat analysis.

## 2. 작곡 / Compose with ACE-Step

추정 BPM(예: 120)에 맞춰 ACE-Step Custom 모드에서 가사를 비우고 인스트루멘털로 작곡합니다.

- 프롬프트 뼈대: `nightclub EDM dance track instrumental, big room house, festival drop, pumping sidechain bass, layered synths, crowd energy, 120 BPM, no vocals`
- Negative: `vocals, singing, lyrics, acoustic, piano ballad, lo-fi, simple beat`
- 길이는 영상보다 길게(예: 60초) 뽑고, 비트가 강한 구간을 골라 씁니다.

Compose in ACE-Step Custom mode with empty lyrics at the estimated BPM (e.g. 120). Generate longer than the video (e.g. 60s) and pick the strongest section.

## 3. 정렬 / Align

음악 비트 위치와 춤 동작 피크를 맞춰 오프셋을 조정합니다. BPM이 미세하게 어긋나면 ffmpeg `rubberband` 필터로 템포를 조정합니다.

```bash
# 템포를 2% 빠르게 / Speed tempo up by 2%
ffmpeg -i bgm.mp3 -filter:a "rubberband=tempo=1.02" bgm_aligned.mp3
```

Align the music beat grid to the choreography peaks by shifting the offset; use ffmpeg's `rubberband` filter for small tempo corrections.

## 4. 믹스 / Mix

해설이 있으면 BGM 볼륨을 낮추고(예: 0.15) 끝 페이드아웃을 적용합니다.

```bash
ffmpeg -i dance.mp4 -i bgm_aligned.mp3 -filter_complex \
  "[1:a]volume=0.15,afade=t=out:st=52:d=3[bgm];[0:a][bgm]amix=inputs=2[a]" \
  -map 0:v -map "[a]" -c:v copy out.mp4
```

With narration, duck the BGM (e.g. volume 0.15) and fade out at the end.

## 주의 / Notes

- 원본 챌린지 음악을 그대로 쓰면 저작권 클레임이 붙을 수 있어, 기본은 새로 작곡한 트랙을 씁니다.
- 비트가 단순하거나 악기가 장면과 안 어울리면 다시 작곡합니다. 댄스 영상은 꽉 찬 클럽 사운드가 기준입니다.

Reusing the original challenge audio can trigger copyright claims, so composing a fresh track is the default. If the beat feels thin or the instrumentation doesn't fit the scene, regenerate.
