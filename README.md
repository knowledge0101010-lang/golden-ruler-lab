# 이도 (Ido) · 금척 (Golden Ruler)

> **표절·사칭 아님.** 독자 창작 + 공개 문서 클린룸. [`NOTICE.md`](./NOTICE.md) · [`LICENSE`](./LICENSE)

| | |
|--|--|
| 언어 | **이도** / **Ido** |
| 랩 | **금척** / **Golden Ruler** (`geumcheok`) |
| 에이전트 | **2 degrees** |

금척(金尺) = **Golden Ruler** (세종 금척). 이도 = **Ido**.  
랩명 **이도원 폐기** (EXAONE 운율 회피).

## 실행

요구 사항: Python 3.11+ (표준 라이브러리만 사용, 설치 불필요).
저장소 루트에서 실행합니다.

```bash
python3 -m geumcheok motif                          # Rust/창제/이도 대응표
python3 -m geumcheok lex examples/안녕.ido          # 최소 렉서 (-v: 토큰 목록)
python3 -m geumcheok translate examples/안녕.ido    # → examples/안녕.cj 생성
python3 -m geumcheok translate examples/안녕.ido --host han   # → examples/안녕.hgl
python3 -m geumcheok run examples/안녕.ido --host cangjie     # 변환 후 cjpm 실행
```

주의:

- `translate`는 입력 파일 옆에 같은 이름의 `.cj`(또는 `.hgl`)를 쓰며,
  기존 파일이 있으면 덮어씁니다. 문자열·주석 안의 키워드는 치환하지 않습니다.
- `run --host cangjie`는 로컬 창제 SDK(`cjpm`)가 필요합니다. 없으면
  변환본 `.cj`만 저장하고 종료 코드 2로 끝납니다. 실행 시 추적 중인
  `smoke_cjpm/src/main.cj`를 변환본으로 덮어씁니다.
- `run --host han`은 형제 디렉터리의 `zodiac-lab/han` 체크아웃이 있을
  때만 동작합니다.

## 검증

```bash
bash scripts/verify.sh   # 컴파일 + 단위 테스트 + JSON 파싱 + 클린룸 스모크(ok=11)
```

GitHub Actions 워크플로는 아직 없습니다. `scripts/verify.sh`가 로컬
검증의 단일 진입점이며, PR 전 반드시 통과해야 합니다.

[`CHARTER.md`](./CHARTER.md) · [`SYMBOL.md`](./SYMBOL.md) · [`NOTICE.md`](./NOTICE.md) ·
[`CONTRIBUTING.md`](./CONTRIBUTING.md) · [`SECURITY.md`](./SECURITY.md)

## Not affiliated

- **Not** LG EXAONE (docs-read contracts only in [`cleanroom/`](./cleanroom/))
- **Not** Huawei Cangjie product (optional local host only)

## Layout

| 경로 | 내용 |
|------|------|
| `geumcheok/` | CLI(`cli.py`), 렉서(`lex.py`), 변환기(`translate.py`) |
| `keywords.json` | 이도 → 창제/Han 키워드 대응표 (단일 출처) |
| `examples/` | `.ido` 예제와 변환본(`.cj`/`.hgl`) |
| `tests/` | 단위 테스트 (`unittest`) |
| `cleanroom/` | 공개 문서 기반 계약 카드 11개 + `engines/` 디스패처 |
| `smoke_cjpm/` | `run --host cangjie`용 cjpm 스모크 프로젝트 |
