# 콘텐츠 구조 검증 규칙

이 문서는 public 콘텐츠 저장소의 자동 구조 검사 범위를 정의한다. 현재 범위는
README의 이벤트 폴더 이름과 필수 한국어 파일, 갤러리 파일 구성, 행사 유형과 공개
멤버의 전역 표시 순서 계약이다. 그 밖의 frontmatter 값, 본문과 번역 내용은
검사하지 않는다.

## 요구사항

### CONTENT-SCHEMA-001 이벤트 번들 기본 구조

- `events/`의 직계 하위 **폴더**는 모두 이벤트 번들이다.
- 폴더 이름은 정확히 다음 정규식과 일치해야 한다.

  ```text
  ^[0-9]{8}-[a-z0-9]+(?:-[a-z0-9]+)*$
  ```

- 각 이벤트 번들 폴더에는 일반 파일 `ko.md`가 반드시 있어야 한다.
- `events/`의 직계 파일과 번들 내부의 이미지·`en.md`·하위 항목은 이 검사의
  대상이 아니다.
- 탈퇴한 멤버는 `published: false`, `listed: false`, `featured: false`로 설정한다. 이전 행사 기록은 유지하고 공개 프로필과 추천 목록에서 제외한다.
- 검사는 외부 package 없이 Python 표준 라이브러리만 사용해야 한다.
- 위반 시 규칙 ID와 저장소 상대 경로를 출력하고 0이 아닌 상태로 종료한다.
- pull request와 `main`·`dev` push의 기존 content validation workflow에서
  테스트와 실제 저장소 검사를 실행한다.

### CONTENT-SCHEMA-002 갤러리 파일 구성

- `gallery/`가 있으면 그 안에는 이벤트와 같은 형식으로 이름을 붙인 폴더만 둔다.
- 각 폴더에는 `ko.md`와 `pixel.webp`를 두고, 영문 제목은 선택 사항인 `en.md`에 넣는다.
- 다른 파일, 하위 폴더, 심볼릭 링크는 허용하지 않는다. 그림과 메타데이터의 실제 내용은 게시 전에 직접 확인한다.

### EVENT-TYPE-001 행사 유형

- 행사별 `ko.md`에 대표 유형 `type`을 하나 적는다. `additional_types`는 선택 항목이다.
- 두 필드에는 README에 있는 유형만 쓰고, 같은 행사의 유형을 중복해서 적지 않는다.
- 한국어와 영어 사이트 모두 `ko.md`의 분류를 사용한다.

### MEMBER-ORDER-001 공개 멤버 전역 표시 순서

- `members/<slug>/ko.md`에서 `listed`가 생략됐거나 `true`인 멤버만
  `All the PyLadies are . . .` 목록에 표시한다.
- 공개 멤버는 역할(`organizer`/`maker`/`member`)로 묶지 않고 `order`의
  오름차순으로 정렬한다. 같은 값이 생기면 이름을 안정적인 보조 정렬값으로
  사용하지만, 현재 공개 멤버의 `order`는 서로 다른 양의 정수여야 한다.
- `order`는 공통 metadata이므로 `ko.md`에서만 관리하고 ko/en 페이지가 같은
  순서를 사용한다.
- 현재 승인된 순서는 다음과 같다.

  1. 윤수진
  2. 차화영
  3. 백찬희
  4. 최혜림

- `members/pyladies-seoul`처럼 `listed: false`인 번들은 이 목록과 순서 검사의
  대상이 아니다.
- 탈퇴한 멤버는 `published: false`, `listed: false`, `featured: false`로 설정한다. 이전 행사 기록은 유지하고 공개 프로필과 추천 목록에서 제외한다.

## 검증표

| 요구사항 ID | 검증 | 상태 | 남은 일 |
|---|---|---|---|
| CONTENT-SCHEMA-001 | `tests/test_validate_content_schema.py`, `scripts/validate_content_schema.py`, `.github/workflows/validate-content.yml` | Covered | |
| CONTENT-SCHEMA-002 | `tests/test_validate_content_schema.py`, `scripts/validate_content_schema.py`, `.github/workflows/validate-content.yml` | Covered | |
| EVENT-TYPE-001 | `tests/test_event_types.py` | Covered | |
| MEMBER-ORDER-001 | `tests/test_member_display_order.py`; web `tests/test_models.py`, `tests/test_views.py`, `tests/test_bakery_views.py`, `tests/test_content_roundtrip.py`; paired ko/en 정적 빌드 | Covered | dev 병합 후 고유 배포 URL에서 최종 순서를 재확인한다. |

## 변경 절차

검사 범위를 다른 frontmatter, 본문 값 또는 카테고리로 넓힐 때는 이 문서와
검증표를 먼저 갱신하고 별도 요구사항 ID와 테스트를 추가한다.
