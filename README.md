# content/ — 사이트 글 저장소

이 폴더가 **PyLadies Seoul 웹사이트의 내용**이에요. 여기 파일을 고쳐서 PR을 올리고,
`main`에 머지되면 사이트에 자동으로 반영돼요. (더 이상 구글 시트 안 씁니다.)

**핵심 규칙: 글 하나 = 폴더 하나.** 그 안에 언어별 파일 `ko.md`(+ 선택 `en.md`)와 이미지를 둬요.

```
content/
├── events/     이벤트  (하나당 폴더)
├── stories/    활동 후기·이야기
├── gallery/    갤러리 픽셀 그림
├── members/    멤버    (하나당 폴더)
├── about/      행동강령 등
└── thanks/     후원·자원봉사·기여 감사 인사
```

> 왜 언어별 파일이냐(gettext `.po` 아니고)는 `docs/I18N_CONTENT_TRANSLATION.md` 참고.

> ⚠️ 이 저장소는 공개예요. 어떤 카테고리에도 개인 이메일이나 전화번호를
> 넣지 마세요. 조직 연락처, 공개 동의를 받은 실명, 의도적으로 공개한
> 입금정보의 기준은 [`docs/CONTENT_PRIVACY.md`](docs/CONTENT_PRIVACY.md)를 따릅니다.

---

## 새 이벤트 올리기

1. `events/` 안에 폴더를 만들어요. **이름은 `날짜-영문제목`** (이게 웹주소가 돼요):

   ```
   events/20260726-git-tutorial-workshop/
   ```
   - 날짜 `YYYYMMDD`(행사 시작일)를 앞에 → 자동 시간순 정렬.
   - **한글 제목은 파일명이 아니라 `ko.md` 안 `title:` 에** 적어요.
   - 자동 검사 범위는 [`docs/CONTENT_SCHEMA.md`](docs/CONTENT_SCHEMA.md)를 따릅니다.

2. 그 안에 **`ko.md`** (한국어):

   ```markdown
   ---
   title: 깃 튜토리얼 워크샵 (2회차)
   type: workshop
   start: 2026-07-26 13:00
   end: 2026-07-26 17:00
   location: 신림 관악청년청
   image: poster.png
   published: true
   links:
   - meetup: https://www.meetup.com/seoul-pyladies-meetup/events/315705865/
   ---

   여기부터 한국어 본문. 마크다운으로 자유롭게.
   ```

3. 영어가 있으면 같은 폴더에 **`en.md`** (선택 — 없으면 한국어로 폴백):

   ```markdown
   ---
   title: Git Tutorial Workshop (2nd Edition)
   location: Seminar Room (4th Floor), Gwanak Youth Center, Sillim
   ---

   English body here.
   ```
   - `title:`과 `location:`은 각각 생략 가능하며, 생략한 값은 한국어로 표시돼요. **본문만 넣어도 돼요.**
   - 날짜·링크 같은 **공통 정보는 `ko.md`에만** 두면 돼요.

4. **사진**은 폴더에 같이 넣고(예: `poster.png`) `image:` 에 파일명을 적어요. 이미지는 언어 공통 — 한 번만.

본문은 `##`로 활동별 소제목을 나누고 그 안에서 필요한 경우 `###`를 써요. 시간과 장소, 참여 방법은 해당 활동 아래에 적어요.

스토리의 `related_events`나 행사의 `related_stories` 중 한쪽에만 폴더 이름을 적으면 두 페이지가 서로 연결돼요. 여러 후기가 있는 행사라면 `ko.md`의 앞부분에 이렇게 적어요.

```yaml
related_stories:
  - 20261109-pycon-tw-2026-recap-csy
  - 20261110-pycontw-2026-review-luna
```

### 이벤트 필드 (`ko.md` frontmatter)

| 필드 | 뜻 | 필수 |
|------|-----|------|
| `title` | 한글 제목 | ✅ |
| `type` | 대표 행사 유형 한 가지 | ✅ |
| `additional_types` | 함께 진행하는 다른 유형 목록 | |
| `start` | 시작 `YYYY-MM-DD HH:MM` (한국시간) | 활동 기록만 있는 경우 생략 |
| `recorded_on` | 모임 날짜를 모를 때 첫 기록의 날짜 `YYYY-MM-DD`. 목록에는 기록 월만 표시해요. | |
| `reviews` | 외부 행사 후기와 관련 글 목록 | |
| `end` | 종료 시각 | |
| `location` | 장소 | |
| `price` | 참가비(원). 무료면 비워둠 | |
| `image` | 폴더 안 사진 파일명, 또는 전체 URL | |
| `published` | `true` 공개 / `false` 숨김 | ✅ |
| `links` | 신청/외부 링크 목록 | |
| `ladies_exclusive` | 공지에서 여성만 참여할 수 있다고 명시한 행사에만 `true`로 설정 | |
| `related_stories` | 이 행사와 연결할 스토리 폴더 이름 목록 | |

- **links 플랫폼**: `meetup` `eventus` `instagram` `twitter` `linkedin`

### 행사 유형 고르기

`ko.md`의 `type`에는 참가자가 주로 하는 활동을 적어요. 한국어와 영어 페이지에서 같은 분류를 사용해요.

- 직접 실습하거나 결과물을 만드는 워크숍은 `workshop`, 진행자를 따라 한 단계씩 배우는 튜토리얼은 `tutorial`이에요.
- 초청 연사의 강연을 듣는 세미나는 `seminar`, 여러 발표와 프로그램이 열리는 컨퍼런스는 `conference`예요.
- 서로 알아가고 경험을 나누는 모임은 `networking`, 함께 공부하는 스터디는 `study`, 책을 읽고 토론하는 북클럽은 `bookclub`이에요.
- 맞는 분류가 없으면 `other`를 써요.

두 가지 형식으로 진행할 때는 `additional_types`에 추가 유형만 적어요. 예를 들어 [Git 워크숍](events/20260321-git-tutorial-workshop/ko.md)은 워크숍과 튜토리얼 양쪽에서 찾을 수 있어요.

```yaml
type: workshop
additional_types: [tutorial]
```

---

## 새 스토리(활동 후기) 올리기

`stories/` 안에 폴더 + `ko.md`. **행사 후기·활동 기록·이야기**를 여기 남겨요 (이벤트는 "홍보", 스토리는 "후기").

```markdown
---
title: 깃 워크샵 2회차 후기
date: 2026-07-27
image: photo.jpg
published: true
related_events:
- 20260726-git-tutorial-workshop-2
---

후기 본문을 마크다운으로. 영어는 `en.md`에.
```

스토리 폴더에 가로형 픽셀 일러스트를 `thumbnail.webp`로 저장하면 Stories 목록과 행사 상세의 관련 스토리 카드에서 썸네일로 사용해요. 한영 페이지에 같은 그림이 나와요. 글을 열면 `image`에 지정한 원본이 보여요. 썸네일이 없으면 카드에도 원본을 써요.

- `date`: 작성일 `YYYY-MM-DD` (목록 정렬용)
- `related_events`: **관련 이벤트 폴더 이름** 목록. 여기 한 번만 적으면 → 이벤트 페이지엔 "Related Stories", 스토리 페이지엔 "Related Events"가 **자동으로 양방향 표시**돼요.
- 파일명(폴더명)은 이벤트처럼 `날짜-영문제목` 권장.

### 행사에 외부 후기 연결하기

[스터디 예시](events/20250109-fluent-python-study/ko.md)처럼 행사의 `ko.md`에 `reviews` 목록을 적어요. 각 글에 `id`, `author`, `date`, `title`, `url`을 넣고 `group`으로 구분해요. 직접 참여한 글은 `review`, 짧은 언급은 `related`예요. 발표나 부스 등으로 나눈 모음 글과 함께 보여 줄 때는 아래 분류도 쓸 수 있어요.

- `en.md`의 `reviews`에 같은 `id`를 키로 적고 제목과 필요한 작성자 표기를 번역해요.
- 영문판이나 연재 글은 같은 항목의 `sources` 목록에 `url`, `label`, `label_en`을 넣어요.
- [대만 파이콘 예시](events/20261017-pycon-taiwan-2026/ko.md)처럼 이미 등록된 스토리의 링크드인 버전이라면 `story`에 스토리 폴더 이름을 적어요. 스토리가 공개되면 해당 카드 아래에 링크가 붙어요.
- 날짜가 없는 모임은 `start`와 `end`를 생략하고 `recorded_on`에 첫 활동 기록이 올라온 날짜를 적어요.

### 링크드인 후기 모음

[2026 아시아 컨퍼런스 후기 모음](stories/20261218-pyladies-con-asia-2026-linkedin/ko.md)처럼 스토리의 `ko.md`에 `related_events`와 `linkedin_posts`를 함께 적어요. 행사 상세에서는 분류별로 원문을 펼쳐 볼 수 있고, 스토리에서는 글마다 요약을 함께 보여 줘요.

- `linkedin_posts` 목록에 글마다 고유한 `id`, 분류 `group`, 작성자 `author`, 게시 추정일 `date`, 원문 `url`, 제목 `title`, 요약 `summary`를 적어요. 게시일은 한국 시간 기준으로 적어요.
- 참가 후기는 `attendee`, 발표 후기는 `speaker`, 자원봉사와 부스 운영 후기는 `volunteer`, 관련 글은 `related`로 구분해요.
- [영문 파일](stories/20261218-pyladies-con-asia-2026-linkedin/en.md)의 `linkedin_posts`에는 같은 `id`를 키로 써서 `title`과 `summary`를 번역해요. 작성자 표기가 다르면 `author`도 적어요.

---

## 갤러리에 픽셀 그림 올리기

AI로 만든 픽셀 그림은 공개할 최종본을 확인한 뒤 올려요. 이 저장소는 공개되어 있으니 원본 사진과 작업 중인 시안은 저장소 밖에 보관해 주세요. `published: false`로 설정해도 저장소에서는 파일이 보여요.

그림마다 `gallery/20260815-pycon-kr-booth/`처럼 날짜와 영문 이름으로 폴더를 만들어요. 완성한 그림은 `pixel.webp`로 저장하고, 같은 폴더에 `ko.md`를 작성해요.

```markdown
---
title: 파이콘 한국 2026 서울 챕터 부스
published: true
event: 20260815-pycon-kr-2026
---
```

`published`에는 따옴표 없이 `true`를 써요. 연결할 행사가 있으면 `event`에 행사 폴더 이름을 적고, 없으면 그 줄을 빼요. 영문 제목은 같은 폴더의 `en.md`에 `---`로 감싼 `title`만 적으면 돼요.

---

## 새 멤버 추가

`members/<이름>/ko.md`:

```markdown
---
name: 홍길동
type: maker
order: 5
intro: 한 줄 소개 (카드에 인용으로 표시)
image: cover.webp
links:
- github: https://github.com/...
- linkedin: https://linkedin.com/in/...
---

여기 본문은 **인터뷰**. 없으면 비워둬도 돼요 (그럼 인터뷰 섹션이 안 뜸).

**Q. 파이썬 어떻게 시작하셨어요?**
A. ...
```

- **type**: `organizer` (운영진) / `maker` / `member`
- **order**: `All the PyLadies are . . .` 목록의 전역 표시 순서. 역할과
  관계없이 작은 숫자가 먼저이며, 공개 멤버끼리 겹치지 않는 양의 정수를 써요.
  이 값은 `ko.md`에만 적고 한·영 페이지가 함께 사용해요.
- **intro**: 짧은 인용(frontmatter) — 카드·목록에 표시. **인터뷰**: 본문(길게) — 상세페이지에만.
- **image**: 사진 파일을 폴더에 넣고(예: `cover.webp`) 파일명을 적어요. 이미지는 언어 공통.
- **links 플랫폼**: `github` `linkedin` `twitter` `discord`
- 영어는 `en.md` — frontmatter `name`·`intro`(영문) + 본문(영문 인터뷰).
- ⚠️ **이메일·전화번호는 절대 넣지 마세요.** 이 저장소는 공개예요.
- 멤버가 나가면 `ko.md`에 `published: false`, `listed: false`, `featured: false`를 설정하고 `order`를 지워요. 기존 프로필 번호는 보존하고 공개 페이지에서는 제외해요.

조직 연락처 allowlist 등 공개 콘텐츠 연락처 보호 규칙은
[`docs/CONTENT_PRIVACY.md`](docs/CONTENT_PRIVACY.md)를 따릅니다.

---

## Thanks to에 감사 인사 추가

`thanks/<영문-슬러그>/ko.md`:

```markdown
---
name: 공개 동의를 받은 표시 이름
type: volunteer
contribution: 2026 Git 워크숍 현장 운영과 사진 촬영
image: cover.webp
order: 10
published: true
---

행사가 매끄럽게 진행되도록 도와주셔서 감사합니다.
```

- **type**: `donor` / `volunteer` / `contributor` / `sponsor` / `partner` / `other`
- **contribution**: 어떤 도움을 주었는지 짧게 적어요.
- 본문: 카드에 표시할 감사 문구를 Markdown으로 적어요.
- **image**: 선택. 폴더 안 사진을 지정하며, 없으면 PyLadies Seoul 로고가 표시돼요.
- **order**: 작은 숫자가 먼저 표시돼요.
- **published**: `false`면 사이트에 표시되지 않아요.
- 영어는 선택 `en.md`에 `name`·`contribution` frontmatter와 영문 감사 문구를 적어요. 비워두면 한국어로 폴백해요.

> ⚠️ 이름과 사진은 배포 즉시 공개됩니다. 당사자에게 공개 동의를 받은 자료만 추가하고, 이메일·전화번호 등 개인 연락처는 절대 넣지 마세요. 익명을 원하면 동의한 표시명을 사용하고 사진을 생략하세요.

---

## 행동강령(About) 고치기

`about/code-of-conduct/ko.md` (한국어), `en.md` (영어) 를 고치면 돼요.

---

## 글 올리는 흐름

1. 브랜치 만들고 파일 추가/수정
2. `main` 또는 `dev` 대상 PR 올리기. 자동 배포 활성화 후에는 PR 생성이나 커밋
   추가 시 dev에서 확인할 수 있어요.
3. 리뷰 후 `main`에 머지하면 prod 사이트에 반영돼요.

dev에서도 `published: true`인 글만 표시돼요. `published: false`인 초안은 숨겨져요.
같은 저장소에서 만든 PR만 자동 반영하며, 공용 dev에는 마지막으로 성공한 배포가
표시돼요. PR을 닫아도 이전 배포로 자동 복원되지는 않아요.

이번 자동화 PR을 올리는 것만으로 새 배포 경로가 활성화되지는 않아요.
콘텐츠의 대상 브랜치와 웹 저장소의 default branch에 필요한 워크플로가 반영되어야
해요. 전달되는 커밋 SHA와 활성화 조건은
[`docs/CONTENT_DISPATCH.md`](docs/CONTENT_DISPATCH.md)에 정리되어 있어요.
