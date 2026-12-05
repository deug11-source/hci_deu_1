# 팀 보고서 칸별 근거 파일 목록

팀 보고서 양식의 칸마다 원자료가 저장소 어디에 있는지만 적었어요. 보고서 문장은 쓰지 않았어요.

**브랜치 줄임말**
| 줄임말 | 브랜치 |
|---|---|
| FB | `claude/funny-babbage-ucrih4` (최신 작업 대부분) |
| NS | `claude/new-session-gw61bd` (기획서 Word, 와이어프레임 그림, 퍼소나 검토) |
| YC | `claude/youthful-cray-m3yihs` (와이어프레임 HTML, P7~P9 인터뷰 옮긴 글) |
| AM | `claude/affectionate-mendel-ia3wef` (로고) |
| EH | `claude/eager-hopper-cy783m` (보고서 자료, 발표 순서) |
| main | `main` (인터뷰 PDF, 최종 퍼소나 그림) |

"없음"은 저장소 어느 브랜치에도 자료가 없다는 뜻이에요.

---

## Ⅰ. 프로젝트 배경 및 목표

| 칸 | 근거 파일 (브랜치: 경로 › 부분) |
|---|---|
| 1-1) 주제를 고른 이유 | FB: `docs/여기맞캠_기획서.md` › 1. 배경 및 문제 정의 |
| 1-1) 비슷한 서비스 비교 | FB: `docs/여기맞캠_기획서.md` › 1. 기존 대안의 한계 (사람에게 묻기, 에브리타임 지도, 네이버 지도·카카오맵) |
| 1-1) 관련 통계와 출처 | 없음 |
| 1-2) 퍼소나가 겪는 불편 | main: `최종_페르소나.png` (주요 불편 사항) · FB: `docs/여기맞캠_기획서.md` › 2.2 페르소나 3종 |
| 1-2) 인터뷰 인용 | FB: `docs/여기맞캠_기획서.md` › 1. 문제 표 "인터뷰 발언", 부록. 인터뷰 참여자별 요약 · 원문: main `261113.pdf` (P1~P6), main `페르소나 인터뷰 P79.pdf` (P7~P9), YC `persona_interview.md` (P7~P9 옮긴 글) |
| 2-1) 서비스 목표 | FB: `docs/여기맞캠_기획서.md` › 3.2 목표, 맨 위 한 줄 소개 |
| 2-2) 클로드로 해 보려 한 것 | 따로 적은 파일 없음. 스킬 설명: FB `.claude/skills/*/SKILL.md` |

## Ⅱ. 프로젝트 추진 내용

### 1. 추진 일정과 방법
| 칸 | 근거 파일 |
|---|---|
| 1-1) 5주 일정표 | 날짜는 아래 파일의 기록에서 찾을 수 있어요. 주차 구분은 FB `.claude/skills/project-map`(3주차 첫 단계), `ut-plan`(4주차 첫 단계), `ut-fix`(5주차) 설명에 있어요 |
| | FB: `docs/여기맞캠_기획서.md` › 머리 표 작성일 (2026-11-13), 변경 기록 |
| | FB: `flow/flow.md` › 결정 기록 (11-20 ~ 12-04) |
| | FB: `design/screens.md` › 점검 기록 (11-20 ~ 12-04) |
| | FB: `ut/claude-ut.md` (11-27), `ut/changes.md` (11-27 ~ 12-04), `ut/insights.md` › 팀 결정 (12-04) |
| | git 커밋 기록 (각 브랜치) |
| 1-2) 데스크톱 앱·팀 계정 사용 방식 | 없음 |
| 1-2) 스킬 사용 방식 | FB: `.claude/skills/*/SKILL.md` (스킬 11개) |
| 1-2) GitHub 팀 저장소 공유 방식 | 없음. 공유 준비 방법은 FB `.claude/skills/share/SKILL.md` |
| 1-3) 팀원 역할 분담, 바뀐 역할 | 없음 |

### 2. 주요 추진 내용
| 칸 | 근거 파일 |
|---|---|
| 2-1) 조사 대상과 방법 | FB: `docs/여기맞캠_기획서.md` › 2.1 인터뷰 개요 |
| 2-1) 알게 된 것 | FB: `docs/여기맞캠_기획서.md` › 1. 문제 표 ①~⑥ |
| 2-1) 퍼소나를 정한 근거 | FB: `docs/여기맞캠_기획서.md` › 2.2 페르소나 3종 · NS: `persona/persona_review.md` (인터뷰 근거 대조, 재분류 제안) |
| 2-2) 핵심 기능을 정한 과정 | FB: `docs/여기맞캠_기획서.md` › 4. 핵심 기능 (MVP), 우선순위와 제외 범위 |
| 2-2) 메뉴 구조도 | 없음. FB `docs/project-map.md` › 비어 있는 것 ("기획서 6.1 화면 목록으로 대신했다") |
| 2-2) 1순위 화면 와이어프레임 | NS: `planning/wireframes/01_home.png` ~ `06_info.png`, `planning/wireframes/여기맞캠_와이어프레임.pdf` · YC: `wireframe.html` · FB: `1.2-search-results.html` |
| 2-2) 클로드 안 중 팀이 고르거나 고친 것 | FB: `flow/plan-check.md` › 4. 팀 결정, 5. 반영한 곳 · FB: `flow/flow.md` › 화면 점검표 "팀 판단" |
| 2-3) 핵심 플로우를 그린 과정 | FB: `flow/flow.md` › 플로우 1~3, 결정 기록 (11-20) · 그림: FB `flow/flow.html` |
| 2-3) 플로우로 찾은 빈 곳과 고친 내용 | FB: `flow/plan-check.md` › 1. 기능에서 플로우로 (판정), 2. 플로우에서 기획서로, 3. 퍼소나로 다시 보기, 4. 팀 결정, 5. 반영한 곳 |
| 2-4) 느낌·색·글자 | FB: `design/style-guide.md` › 느낌 세 단어, 색, 글자, 모양, 마스코트, 바뀐 기록 |
| 2-4) 화면 제작 순서 | FB: `design/screens.md` › 화면 순서표 |
| 2-4) 와이어프레임에서 달라진 점 | FB: `design/screens.md` › 화면 순서표 아래 설명 (1.1, 2.0, 2.2, 2.4, 3.0) · FB: `docs/project-map.md` › 화면 목록 |
| 2-5) 평가 목표와 과제 | FB: `ut/plan.md` › 평가 목표, 과제 1~3 |
| 2-5) 클로드 가상 평가 진행 방법 | FB: `ut/claude-ut.md` 머리말 · FB `.claude/skills/ut-claude/SKILL.md` |
| 2-5) 사용자 3명 섭외 방법 | 섭외 방법은 없음. 참가자 조건: FB `ut/plan.md` › 참가자 조건 (사람 UT) |
| 2-5) 사용자 평가 진행 방법 | FB: `ut/plan.md` › 질문, 진행 대본 · FB `ut/sheet.md` (관찰 기록지) · FB `ut/interview.html` |
| 2-6) 먼저 고친 문제와 이유 | FB: `ut/findings.md` › 문제 목록 (결정, 이유, 고칠 순서) · FB `ut/changes.md` · EH: `report/materials.md` › 2. 바꾸기 전과 뒤 표 |
| 2-6) 미룬 문제와 이유 | FB: `ut/findings.md` › 문제 목록 (F16·F17·F18) · FB `ut/insights.md` › 팀 결정 |

### 3. 클로드 활용 과정
| 칸 | 근거 파일 |
|---|---|
| 3-1) 직접 프롬프트 구간과 스킬 구간 | 스킬 이름과 설명: FB `.claude/skills/*/SKILL.md` · 스킬로 한 작업은 기록 곳곳에 "/flow", "/plan-check", "/design 점검", "/ut-fix" 등으로 적혀 있음 (FB `flow/flow.md` 결정 기록, `design/screens.md` 점검 기록) |
| 3-1) 실제로 보낸 말 | 없음. 기록에 "팀 요청"으로만 남아 있음 (FB `ut/changes.md` 각 항목 제목) |
| 3-2) 시행착오와 개선 | 따로 정리한 파일 없음. 다시 고친 흔적: FB `ut/insights.md` › 클로드 UT와 비교 메모 (F2를 고쳤지만 사람 UT에서 다시 나옴) · FB `ut/changes.md` (엘리베이터 위치 여러 번 고침, 마스코트 교체 등) |
| 3-3) 클로드가 한 일과 팀이 정한 일 | FB: `flow/flow.md` › 결정 기록 · FB `flow/plan-check.md` › 4. 팀 결정 · FB `ut/findings.md` › 결정 칸 · FB `ut/insights.md` › 팀 결정 · FB `ut/changes.md` "(팀)", "팀 확인 필요" 표시 |

## Ⅲ. 프로젝트 추진 결과

| 칸 | 근거 파일 |
|---|---|
| 1-1) 서비스 이름, 한 줄 소개 | FB: `docs/project-map.md` › 서비스 · FB `docs/여기맞캠_기획서.md` › 3.1 서비스 소개 |
| 1-1) 핵심 기능 목록 | FB: `docs/여기맞캠_기획서.md` › 4. 핵심 기능 (MVP) |
| 1-1) 최종 퍼소나 | main: `최종_페르소나.png` |
| 1-1) 로고 | FB: `design/assets/logo.webp` · AM: `logo/yeogimatcam_logo.png`, `logo/yeogimatcam_icon.png` |
| 1-2) 플로우 그림 | FB: `flow/flow.html` (전체 서비스 플로우, 플로우 1~3) |
| 1-2) 핵심 플로우 단계별 설명 | FB: `flow/flow.md` › 플로우 1 표 |
| 1-3) 화면 이미지 | 보내 드린 `여기맞캠_화면캡처.zip` (9장, 핵심 플로우 순서, `design/mockup.html`에서 찍음). 저장소에는 없음 |
| 1-3) 화면 이름, 하는 일, 주요 버튼 | EH: `report/materials.md` › 3. 최종 화면 목록 · FB `design/screens.md` |
| 1-4) 과제별 성공 인원 | FB: `ut/findings.md` › 과제별 결과 (사람 UT) |
| 1-4) 문제 목록과 심각도 | FB: `ut/findings.md` › 요약, 문제 목록 (F1~F18) |
| 1-4) 클로드 평가와 사용자 평가 비교 | FB: `ut/findings.md` › 클로드와 사람 비교 · FB `ut/insights.md` › 클로드 UT와 비교 메모 · 클로드 결과: FB `ut/claude-ut.md` |
| 1-4) 고친 문제의 전후 화면 | 바꾼 뒤 화면: 화면 캡처 04(길 고르기), 07(4층 평면도) 등 · 바꾸기 전 화면: 없음 |
| 1-4) 고친 문제의 근거 | FB: `ut/changes.md` (F1~F11 근거, 바꾸기 전, 바꾼 뒤) · EH `report/materials.md` › 2. 바꾸기 전과 뒤 표 (F12~F18 포함) |
| 2-1) 쓸 사람과 상황 | FB: `docs/여기맞캠_기획서.md` › 5. 사용자 시나리오, 7. 데이터 확보 및 운영 방안 › 도입 단계 |
| 2-1) 쓰면 좋아지는 점 | FB: `docs/여기맞캠_기획서.md` › 8. 기대 효과 및 검증 계획 › 기대 효과 |
| 2-2) 클로드로 하기 어려웠던 것 | 따로 정리한 파일 없음. 클로드가 확인하지 못해 팀에 넘긴 것: FB `ut/changes.md` "팀 확인 필요" 항목 (지름길 거리·시간 예시, 정류장 이름, 엘리베이터 위치 등) |
| 2-2) 클로드 가상 평가가 놓친 것 | FB: `ut/findings.md` › 클로드와 사람 비교 (F13 도착 완료, F14 엘리베이터 위치) |
| 2-2) 시간이 더 있다면 할 일 | FB: `design/screens.md` (2.3 주변 랜드마크 "대기") · FB `ut/changes.md` › 1.1 '주변 보기' 삭제 (F4를 어디서 보여줄지 다시 정해야 함) · FB `ut/findings.md` (F16·F17·F18 안 고침) |

## Ⅳ. 참고문헌

| 칸 | 근거 파일 |
|---|---|
| 조사 자료 | main: `261113.pdf`, `페르소나 인터뷰 P79.pdf` |
| 참고한 서비스 | FB: `docs/여기맞캠_기획서.md` › 기존 대안의 한계 (에브리타임, 네이버 지도, 카카오맵) |
| 지도·시설 자료의 출처 | FB: `design/screens.md` › 점검 기록 (11-27, 학교 홈페이지 캠퍼스맵 deu.ac.kr, 캠퍼스 안내도) · FB `ut/changes.md` (학교 홈페이지 셔틀버스 안내 2025.06.05 수정, 네이버 지도) |
| 통계의 출처 | 없음 |

## 부록

| 칸 | 근거 파일 |
|---|---|
| 1. 영향이 컸던 프롬프트 | 없음 |
| 1. 사용한 스킬 이름 | FB: `.claude/skills/` (project-map, flow, plan-check, add-screen, design, ut-plan, ut-claude, ut-result, ut-fix, share, report) |
| 2. 퍼소나 원본 자료 | main: 인터뷰 PDF 2개, `최종_페르소나.png` · NS `persona/persona_review.md` |
| 2. 평가 계획, 질문지 | FB: `ut/plan.md` (질문, 진행 대본), `ut/sheet.md`, `ut/interview.html` |
| 2. 참가자별 기록 (P1~P3) | 저장소에 없음. FB `ut/notes/`에는 `.gitkeep`만 있음 (`ut/insights.md`는 `ut/notes/P1.md`~`P3.md`를 근거로 적혀 있음) |
| 3. 본문에 못 넣은 화면 이미지 | 화면 캡처 9장 (보내 드린 zip) · NS 와이어프레임 그림 6장 |
| 3. 저장소 주소 | https://github.com/deug11-source/hci_deu_1 |
| 3. 눌러 보는 화면 링크 | 파일: FB `design/prototype.html`, `design/mockup.html`, `app/index.html`. 공개 링크는 저장소에 기록 없음 (공유 방법: FB `.claude/skills/share/SKILL.md`) |
