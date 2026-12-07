# 개요

이 저장소는 개인이 만든 개발 지휘 계층의 공개 입구입니다. GNOME Orca 스크린 리더가 아니고, 특정 모델 회사의 공식 제품도 아닙니다.

핵심 규칙은 코드로 고정되어 있습니다. 작업을 수행한 에이전트의 성공 보고는 배포 상태가 아닙니다. 배포는 개정 핀을 독립적으로 다시 계산하고, 지정된 사람이 그 핀을 승인한 뒤에만 가능합니다. 자원 임대가 거부되면 결과는 `not_run`이며, 테스트를 통과한 것으로 적거나 모델 실패로 바꾸지 않습니다.

비공개 브로커, 세션 기록, 운영 설정은 포함하지 않았습니다. 2026-12-06 기록에 남은 시험 수치와 감사 거부는 재실행하지 않았으므로 사례 연구에서 `REPORTED` 또는 `NOT_RUN`으로만 적습니다.

2026-12-07 기준으로 GitHub 계정 `fixitneo`는 생성된 지 70일입니다. Claude for Open Source 약관은 2년 이상 된 계정을 요구합니다. 숫자 기준의 메인테이너 조건도 확인되지 않았습니다. 신청서는 제출하지 않았습니다.

실행:

```bash
python -m unittest discover -s tests -v
python examples/evidence_gate_demo.py
```

영어 문서가 기준입니다. 구조는 [ORCA_SYSTEM_MAP.md](../../ORCA_SYSTEM_MAP.md), 사례는 [TECHNICAL_CASE_STUDIES.md](../../TECHNICAL_CASE_STUDIES.md)에 있습니다.
