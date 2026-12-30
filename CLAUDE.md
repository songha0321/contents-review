# CLAUDE.md

콘텐츠평가 2.0(콘평2.0) 분석. TA 지원서의 문항 선정 사유에서 인사이트를 뽑는 데까지가 범위이고, 평가 항목은 만들지 않는다. StarterPack TA 후보 선정과는 별개 프로젝트다.

필요한 패키지: `openpyxl`, `matplotlib`, `fontTools`. 모두 프로젝트 루트에서 실행한다.

## 공개 레포 주의

이 레포는 공개 상태다. `data/`, `output/`과 지원자 번호별 판정이 든 스크립트는 `.gitignore`로 제외했다. `git add -f`로 올리지 않는다. 외부 문서에는 집계 수치만 쓴다.

## 명령

```bash
python3 scripts/make_summary.py <받은시트.xlsx>   # 요약 이미지 두 장 → output/figures/
python3 scripts/build_stats.py; python3 scripts/build_stats_area.py   # 통계 탭 표 → output/paste/
zsh scripts/clip_html.sh output/paste/stats_area.html   # HTML 표를 서식째 클립보드로
```

## 데이터 흐름

**콘평2.0:** 시트 → xlsx 내보내기 → 스크립트 → `output/paste/` → Chrome에서 붙여넣기 → 다시 내보내 대조. 사람이나 AI가 판정한 값은 코드 안에 정본으로 들어 있다.
- `ko_coding.py`: 국어 선정 사유 분류. `output/insight/ko_coded.json` 생성
- `area_columns.py`: 국어/수학 영역. `ko_coded.json`에 의존
- `source_std.py`(규칙), `source_manual.py`(수동 판정), `fill_numbers.py`: 문항 출처 통일과 번호 채우기

`data/`의 `applications.db`, `raw/raw_dedup.csv`, `extracted/scorecards.tsv`는 StarterPack 폴더에서 복사한 사본이며 `build_columns.py`만 쓴다.

## 시트 작업 주의

- **여러 명이 동시에 고친다.** 통째로 바꾸지 말고 필요한 칸만 붙여넣는다. 작업 직전에 새로 내보내 `output/backup_<날짜>/`에 두고, 작업 후 다시 받아 비교한다.
- **열 위치가 자주 바뀐다.** 머리글은 2행, 데이터는 3행부터다. 2026-12-27 저녁 기준 `N` 문항 출처, `O` 국어 영역, `P` 수학 영역, `Q` GOOD(다른 편집자가 추가), `R` 선정 이유, `S` 해설, `U` 영상 링크, `V` 못 뽑은 칸이다.
- **`make_summary.py`와 `build_stats.py`는 열 문자를 직접 쓰며 `GOOD` 열이 생기기 전 기준이다.** 다시 돌리기 전에 `Q` 이후 열 문자를 한 칸씩 옮겨야 한다. `build_columns.py`, `verify_sheet.py`는 더 오래된 머리글 기준이다.
- **행 순서를 믿지 않는다.** 시트가 영역순으로 정렬되어 `output/paste/영역열.tsv`처럼 순서대로 붙이는 파일은 지금 그대로 쓰면 어긋난다. `verify_area.py`의 행 단위 대조도 마찬가지다. 행은 일련번호 + 지원과목으로 찾는다.
- **순번과 일련번호는 다르다.** 순번(B)은 시트의 행 번호, 일련번호(C)는 지원자 번호이며 PDF 파일명과 같다.
- **빨간 칸(`#E06666`)** 은 사람이 확인해야 하는 칸이다. 출처는 해당 지원자나 같은 문항을 고른 다른 지원자의 PDF에 붙은 문제 사진으로 확인할 수 있다.
- **Sheets 커넥터는 이 시트에 권한이 없었다.** 읽기는 Drive 커넥터의 xlsx 내보내기, 쓰기는 Chrome으로 한다.
- **Chrome 입력:** 이름 상자로 이동하기 전에 시트가 다 떴는지 화면으로 확인한다(덜 뜬 상태에서 입력하면 A1에 들어간다). 한글로 시작하는 값은 Return으로 편집 모드에 들어간 뒤 입력한다.
- `통계` 탭은 전부 `지원서 DB`를 참조하는 수식이다. 값을 직접 쓰지 않는다.

## 표기 규칙

- 사용자에게 보이는 문구에 가운뎃점을 쓰지 않는다. 나열은 쉼표, 영역 이름은 띄어쓰기 없는 슬래시(`법/경제`, `지수/로그`).
- 학력평가는 시행연도 + 1을 학년도로 적는다(2025년 10월 시행 = `2026학년도 10월 학력평가`).
- 영역 색은 문학 노랑, 독서 하늘, 언어와 매체 보라, 수1 초록, 수2 주황, 미적분 보라.
