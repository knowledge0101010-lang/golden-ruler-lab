# Contributing

이도(Ido) 언어와 금척(Golden Ruler) 랩에 기여해 주셔서 감사합니다.

## 원칙

- **클린룸 규칙**: `cleanroom/`은 공개 문서(docs-read) 기반 계약 카드만
  둡니다. 업스트림 소스 클론, 모델 가중치 다운로드, LG EXAONE 또는
  Huawei Cangjie와의 제휴·사칭을 암시하는 문구를 추가하지 마세요.
  자세한 내용은 [`NOTICE.md`](./NOTICE.md)와
  [`cleanroom/METHOD.md`](./cleanroom/METHOD.md)를 보세요.
- 키워드 대응은 [`keywords.json`](./keywords.json)이 단일 출처입니다.
  매핑을 바꾸면 테스트도 함께 갱신하세요. 문자열·주석 안의 키워드는
  치환되지 않는 것이 규격입니다.
- 런타임 의존성은 표준 라이브러리만 사용합니다.

## 검증 (PR 전 필수)

```bash
bash scripts/verify.sh             # 테스트 + JSON + 클린룸 스모크(ok=11)
python3 -m geumcheok motif
python3 -m geumcheok lex examples/안녕.ido
```

`run` 명령은 로컬 `cjpm`이 있을 때만 실행되며
`smoke_cjpm/src/main.cj`를 덮어쓰므로, 그 변경은 커밋에 포함하지 마세요.

## 보안 문제

공개 이슈 대신 [`SECURITY.md`](./SECURITY.md)의 절차를 따라 주세요.
