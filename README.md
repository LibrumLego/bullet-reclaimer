# 탄환 회수자 - Bullet Reclaimer

> 단 한 발의 탄환을 벽에 반사시켜 적을 제거하고, 무방비 상태에서 직접 회수하는 탑다운 리코셰 액션 게임.

[웹 플레이](https://librumlego.github.io/bullet-reclaimer/) · [소스 코드](https://github.com/LibrumLego/bullet-reclaimer) · [NAN 2026](https://nan2026.nhn.com/)

## 게임 개요

플레이어는 한 발의 탄환만 보유한다. 마우스를 누르는 동안 시간이 멈추고 최초 발사 방향을 결정할 수 있다. 발사 후에는 탄환의 모든 이동 결과가 확정될 때까지 플레이어와 적이 멈춘다. 탄환이 멈추면 플레이어는 비무장 상태가 되어 강화된 적을 피해 탄환을 회수해야 한다.

5개 구역을 돌파한 뒤, 보호막 4단계와 돌진·점프·탄막 패턴을 가진 코어 보스를 처치하면 게임을 완료한다. 일반 구역은 매 진입 시 무작위 시드로 맵 배치를 만들며, 화면 상단의 `SEED`로 같은 전장을 다시 확인할 수 있다. 보스전은 설계된 고정 전장이다.

## 조작법

| 입력 | 동작 |
| --- | --- |
| `WASD` 또는 방향키 | 이동 |
| 마우스 좌클릭 길게 | 시간 정지 후 최초 발사 방향 조준 |
| 좌클릭 놓기 | 탄환 발사 |
| 우클릭 또는 `Esc` | 조준 취소 |
| `R` | 현재 구역을 새 시드로 재시작 |

## 규칙

- 탄환은 벽과 장애물에 최대 5회 반사된다.
- 적, 플레이어, 플레이어의 탄환은 모두 한 번 맞으면 파괴된다.
- 탄환이 비행하거나 바닥에 멈춘 뒤에는 적이 더 적극적으로 움직인다.
- 적과 탄환이 가까워질수록 회수 경고와 위험 보상(`RISK`)이 커진다.
- 사수 적은 조준 경고 후 탄환을 발사한다. 일부 적과 보스는 예고 후 돌진한다.

## 실행 방법

### 웹 플레이

https://librumlego.github.io/bullet-reclaimer/

별도 설치나 유료 라이선스 없이 최신 데스크톱 브라우저에서 실행할 수 있다.

### 로컬 실행

```powershell
npm install
npm run dev
```

배포 빌드와 테스트:

```powershell
npm run build
npm test
```

## 제출 자료

| 제출물 | 경로 / 링크 |
| --- | --- |
| 플레이 가능한 웹 빌드 및 전체 소스 | [GitHub Pages](https://librumlego.github.io/bullet-reclaimer/) / [GitHub](https://github.com/LibrumLego/bullet-reclaimer) |
| 플레이 동영상 | YouTube URL은 영상 업로드 후 기입 |
| 게임 소개 및 설명 문서 | [PDF](output/pdf/bullet-reclaimer-game-introduction.pdf) |
| AI 활용 기술 문서 | [PDF](output/pdf/bullet-reclaimer-ai-usage.pdf) |
| 팀 소개 문서 | [PDF](output/pdf/bullet-reclaimer-team-introduction.pdf) |

## 기술 구성 및 검증

- Phaser 3, TypeScript, Vite
- GitHub Actions와 GitHub Pages 자동 배포
- 충돌·경로 탐색·위험 보상·상태 전이·시드 맵 검증 자동 테스트
- `npm run build`와 22개 자동 테스트 통과 기준으로 반영

## 외부 라이브러리와 에셋

- 게임 코드와 게임 내 효과음은 프로젝트에서 직접 구현했다.
- 캐릭터 이동 시트와 아레나 바닥 이미지는 OpenAI Image Generation을 이용해 생성한 뒤, 크로마키 제거·프레임 분리·발 기준선 정렬을 거쳐 프로젝트 전용 에셋으로 사용했다.
- 런타임 라이브러리: [Phaser 3](https://phaser.io/) (MIT), [TypeScript](https://www.typescriptlang.org/) (Apache-2.0), [Vite](https://vite.dev/) (MIT).

상세한 AI 사용 내역과 프롬프트는 [AI 활용 기술 문서](output/pdf/bullet-reclaimer-ai-usage.pdf)에 정리되어 있다.
