![Bullet Reclaimer](portfolio-banner.svg)

<div align="center">
<h3>시간을 멈춰 도탄을 설계하고, 단 한 발의 탄환을 직접 회수하는 웹 액션 게임.</h3>
<p>TypeScript · Phaser 3 · Vite · GitHub Pages</p>
<p><a href="https://app.notion.com/p/3b7694a29402810e9b12d686ce72df94">프로젝트 스토리 ↗</a> · <a href="https://librumlego.github.io/bullet-reclaimer/">바로 플레이 ↗</a> · <a href="https://github.com/LibrumLego">개발자 포트폴리오 ↗</a></p>
</div>

---

## At a glance

| 제품 경험 | 구현 포인트 |
| :--- | :--- |
| 시간을 멈춰 도탄을 설계하고, 단 한 발의 탄환을 직접 회수하는 웹 액션 게임. | 조준 → 발사 → 회수의 상태 전환과 반사 궤적, 적의 압박을 게임 규칙으로 연결합니다. |

개인 프로젝트 · 브라우저 플레이 가능

<details>
<summary><strong>기능 · 구조 · 로컬 실행 가이드</strong></summary>

# 탄환 회수자 · Bullet Reclaimer

> 시간을 멈춰 단 한 발의 반사 궤적을 설계하고, 무방비 상태로 탄환을 회수하는 탑다운 액션 게임.

[플레이하기](https://librumlego.github.io/bullet-reclaimer/) · [NAN 2026 Game × AI Hackathon 제출 프로젝트](https://nan2026.nhn.com/)

## 핵심 한 줄

**총알은 단 한 발. 쏜 뒤에는 직접 주워 와야 한다.**

탄환은 적과 플레이어 모두를 한 번에 쓰러뜨린다. 조준과 탄환 비행 중에는 전장이 멈추며, 탄환이 멈춘 뒤 플레이어와 적이 동시에 다시 움직인다. 빗나간 탄환을 회수하러 가는 길 자체가 다음 전투의 리스크가 된다.

## 현재 플레이 버전

- `WASD` 또는 방향키: 이동
- 마우스 버튼을 누르고 있는 동안: 시간 정지 및 반사 경로 조준
- 마우스 버튼을 놓기: 탄환 발사
- 조준 중 우클릭 또는 `Esc`: 조준 취소 후 즉시 전투 재개
- `R`: 즉시 재시작
- 탄환: 벽과 장애물에 최대 5회 반사
- 적, 플레이어, 자신의 탄환: 모두 한 번 맞으면 즉사
- 탄환 비행 중 플레이어와 적 모두 정지해 도탄 결과에 집중
- 탄환 미보유 중 적 이동 속도 20% 상승, 눈빛·경고 테두리 강화
- 회수 단계에서는 적 경로 갱신과 돌진 재사용 시간이 단축
- 후반 적 수가 줄면 추가 압박, 돌진 공격과 근접 회피 슬로모션 발동
- 먼 거리 회수·도탄·연속 처치·근접 회피에 따른 `RISK` 보너스 점수

5개의 전투 구역은 반사 각도와 회수 경로를 단계적으로 익히도록 구성되어 있습니다. 적을 모두 제거하면 다음 구역으로 이동하며, 마지막 구역에서는 보호막을 세 번 파괴해야 하는 코어 보스가 등장합니다. 적에게 닿거나 돌아온 탄환에 맞으면 즉시 실패합니다.

## 게임 루프

1. 적이 움직이는 상황에서 안전한 위치를 잡는다.
2. 마우스를 누르면 시간이 멈추고 반사 예상 궤적이 표시된다.
3. 발사하면 전장은 정지한 채 탄환의 도탄 결과가 끝까지 재생된다.
4. 탄환이 멈추면 시간이 다시 흐르고, 적을 피해 접근해 회수한다.
5. 모든 적을 제거할 때까지 반복한다.

## 개발 현황

- [x] Phaser + TypeScript + Vite 웹 게임 기반
- [x] GitHub Pages 자동 배포
- [x] 조준 중 시간 정지와 다중 반사 가이드
- [x] 단일 탄환 발사, 반사, 정지, 회수
- [x] 적 추적, 연속 충돌 판정, 승리/실패 및 재시작
- [x] 데이터 기반 스테이지 5개와 보호막 보스 1종
- [x] 코드 생성 효과음, 파티클, 카메라 흔들림, 시간 정지 연출
- [x] 코드 생성 픽셀 캐릭터·적·대형 보스와 현대적인 전술 아레나
- [x] 가속·감속 기반 플레이어 이동과 보간된 적 추적 움직임
- [x] 시드 기반 아레나와 지면 접지 판정, 이동 상태에 따른 캐릭터 모션
- [x] 플레이어·추적 적의 다중 프레임 달리기 애니메이션과 방향 전환
- [x] 탄환 미보유·후반 압박·돌진·근접 회피·위험 보상 시스템
- [x] 압축 전장·고빈도 추적·조준 취소로 회수 판단 압박 강화
- [x] 게임·스테이지·충돌·사운드 모듈 분리
- [ ] 제출용 플레이 영상 및 PDF 문서 완성

## 기술 구성

- [Phaser 3](https://phaser.io/): 2D 렌더링과 입력 처리
- [TypeScript](https://www.typescriptlang.org/): 게임 상태와 반사 로직
- [Vite](https://vite.dev/): 개발 및 정적 웹 빌드
- GitHub Actions + GitHub Pages: 자동 배포

그래픽 구성에는 코드 기반 도형·효과와 `src/assets`의 캐릭터 스프라이트 이미지가 함께 사용됩니다. AI 활용 과정은 아래 활용 기록에서 확인할 수 있습니다.

## 로컬 실행

```powershell
npm.cmd install
npm.cmd run dev
```

프로덕션 빌드:

```powershell
npm.cmd run build
npm.cmd run preview
```

충돌 계산 테스트:

```powershell
npm.cmd test
```

Windows 환경에서 개발 서버는 `127.0.0.1`에만 바인딩됩니다.

## 제출 문서

- [AI 활용 기록](docs/ai-usage-log.md)
- [사전과제 제출 체크리스트](docs/submission-checklist.md)
- [게임 소개 및 설명 PDF](output/pdf/bullet-reclaimer-game-introduction.pdf)
- [AI 활용 기술 PDF](output/pdf/bullet-reclaimer-ai-usage.pdf)
- [45초 플레이 영상 촬영 구성](docs/video-shot-list.md)


</details>

---

<sub>Jimin Kook · LibrumLego / 프로젝트 설명과 실행 가이드는 저장소 기준으로 관리합니다.</sub>
