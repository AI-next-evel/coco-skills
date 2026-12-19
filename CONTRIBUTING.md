# 기여 안내 / Contributing

coco-skills에 관심을 가져주셔서 감사합니다. 버그 신고, 기능 제안, 문서 개선, 코드 기여 모두 환영합니다.

Thanks for your interest in coco-skills. Bug reports, feature requests, documentation improvements, and code contributions are all welcome.

## 이슈 작성 / Filing issues

- 버그를 신고할 때는 사용한 영상 형식(길이·해상도·프레임레이트), 실행한 명령, 실제 출력과 기대한 출력을 함께 적어주세요.
- 기능 제안은 어떤 작업 흐름에서 필요한지, 지금은 어떻게 우회하고 있는지를 적어주시면 검토가 빠릅니다.
- 개인정보나 저작권이 있는 원본 영상 파일은 이슈에 첨부하지 마세요. 재현 정보만으로 충분합니다.

When filing a bug, include the video format (duration, resolution, frame rate), the command you ran, and the actual vs. expected output. For feature requests, describe the workflow you need it for and your current workaround. Please do not attach private or copyrighted source videos to issues.

## 코드 기여 / Code contributions

1. 저장소를 포크하고 기능 브랜치를 만듭니다.
2. 변경 사항은 한 가지 주제만 담아주세요. 관련 없는 수정은 별도 PR로 나눠주세요.
3. `beat_analyze.py`를 수정할 때는 수정 전후 BPM 추정 결과를 PR 설명에 적어주세요.
4. 문서를 수정할 때는 한국어와 영어 설명이 어긋나지 않게 함께 고쳐주세요.

1. Fork the repository and create a feature branch.
2. Keep each pull request focused on a single topic.
3. When changing `beat_analyze.py`, include before/after BPM estimates in the PR description.
4. When editing docs, keep the Korean and English text in sync.

## 라이선스 / License

기여하신 코드는 프로젝트와 같은 MIT 라이선스로 배포됩니다.

Contributions are licensed under the same MIT license as the project.
