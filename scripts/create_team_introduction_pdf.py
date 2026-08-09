from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output" / "pdf" / "bullet-reclaimer-team-introduction.pdf"

NAVY = colors.HexColor("#172033")
INK = colors.HexColor("#263246")
MUTED = colors.HexColor("#657188")
PURPLE = colors.HexColor("#8257E6")
TEAL = colors.HexColor("#23B8A5")
PANEL = colors.HexColor("#F3F5F9")
LINE = colors.HexColor("#D9DFE9")


def register_fonts() -> None:
    pdfmetrics.registerFont(TTFont("Malgun", "C:/Windows/Fonts/malgun.ttf"))
    pdfmetrics.registerFont(TTFont("MalgunBold", "C:/Windows/Fonts/malgunbd.ttf"))


def make_styles() -> dict[str, ParagraphStyle]:
    base = getSampleStyleSheet()
    return {
        "kicker": ParagraphStyle("kicker", parent=base["Normal"], fontName="MalgunBold", fontSize=8.5, leading=11, textColor=PURPLE, spaceAfter=3),
        "title": ParagraphStyle("title", parent=base["Normal"], fontName="MalgunBold", fontSize=25, leading=32, textColor=NAVY, spaceAfter=5),
        "subtitle": ParagraphStyle("subtitle", parent=base["Normal"], fontName="Malgun", fontSize=11, leading=17, textColor=MUTED, spaceAfter=12, wordWrap="CJK"),
        "h1": ParagraphStyle("h1", parent=base["Heading2"], fontName="MalgunBold", fontSize=14, leading=20, textColor=NAVY, spaceBefore=8, spaceAfter=6),
        "body": ParagraphStyle("body", parent=base["BodyText"], fontName="Malgun", fontSize=9.3, leading=15, textColor=INK, spaceAfter=6, wordWrap="CJK"),
        "small": ParagraphStyle("small", parent=base["BodyText"], fontName="Malgun", fontSize=7.7, leading=11.2, textColor=MUTED, wordWrap="CJK"),
        "table_head": ParagraphStyle("table_head", parent=base["Normal"], fontName="MalgunBold", fontSize=8, leading=11, textColor=colors.white, wordWrap="CJK"),
        "table": ParagraphStyle("table", parent=base["Normal"], fontName="Malgun", fontSize=8, leading=12, textColor=INK, wordWrap="CJK"),
        "callout": ParagraphStyle("callout", parent=base["Normal"], fontName="MalgunBold", fontSize=11, leading=17, textColor=NAVY, alignment=1, wordWrap="CJK"),
    }


S = make_styles()


def p(text: str, style: str = "body") -> Paragraph:
    return Paragraph(text, S[style])


def footer(canvas, doc) -> None:
    canvas.saveState()
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.4)
    canvas.line(doc.leftMargin, 13 * mm, A4[0] - doc.rightMargin, 13 * mm)
    canvas.setFont("Malgun", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(doc.leftMargin, 8.5 * mm, "NAN 2026 Game × AI Hackathon | Bullet Reclaimer - 팀 소개")
    canvas.drawRightString(A4[0] - doc.rightMargin, 8.5 * mm, str(doc.page))
    canvas.restoreState()


def section(title: str) -> list:
    return [Spacer(1, 2), p(title, "h1"), HRFlowable(width="100%", thickness=0.6, color=LINE, spaceAfter=5)]


def table(rows: list[tuple[str, ...]], widths: list[float]) -> Table:
    data = [[p(cell, "table_head") for cell in rows[0]]]
    data += [[p(cell, "table") for cell in row] for row in rows[1:]]
    result = Table(data, colWidths=widths, hAlign="LEFT", repeatRows=1)
    result.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, PANEL]),
        ("GRID", (0, 0), (-1, -1), 0.35, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return result


def build() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    story = [
        p("TEAM INTRODUCTION", "kicker"),
        p("LibrumLego 팀 소개", "title"),
        p("Bullet Reclaimer | 2인 협업, 역할 분담과 검증 근거", "subtitle"),
        Table([[p("국지민 팀장이 게임 핵심 루프와 시각 콘텐츠를 이끌고, 박재현 팀원이 시스템 통합과 재현 기반 QA를 담당해 완성도를 높였다.", "callout")]], colWidths=[172 * mm], style=TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#E6F8F5")),
            ("BOX", (0, 0), (-1, -1), 0.5, TEAL),
            ("LEFTPADDING", (0, 0), (-1, -1), 12), ("RIGHTPADDING", (0, 0), (-1, -1), 12),
            ("TOPPADDING", (0, 0), (-1, -1), 11), ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
        ])),
        *section("팀 구성"),
        table([
            ("팀원", "주요 역할", "담당 영역"),
            ("국지민<br/>(LibrumLego)", "팀장 · 게임플레이 및 비주얼 리드", "프로젝트 방향과 핵심 탄환 루프 설계, 적·보스 패턴, 픽셀 스프라이트·애니메이션·아레나 비주얼, GitHub Pages 배포와 최종 통합"),
            ("박재현<br/>(JH2205 / qkrwo)", "시스템 통합 및 QA 리드", "5구역 시스템 통합, 충돌·경로 탐색·상태 규칙 검토, 위험 보상과 난이도 피드백, 재현 영상 기반 버그 검증, 빌드·테스트·제출물 점검"),
        ], [38 * mm, 48 * mm, 86 * mm]),
        *section("공동 담당"),
        p("게임 콘셉트 결정, 난이도 조정, AI 산출물의 채택과 폐기, 브라우저 플레이 테스트, 커밋 통합과 최종 제출 검수는 두 팀원이 함께 검토하고 확정했다."),
        *section("협업 방식"),
        table([
            ("단계", "협업 절차"),
            ("1. 제안", "플레이 중 발견한 문제를 스크린샷·화면 녹화로 재현하고 기대 동작을 정의"),
            ("2. 구현", "기능 단위로 코드와 에셋을 수정하고 로컬 빌드에서 확인"),
            ("3. 통합", "원격 main 최신 변경과 로컬 수정사항을 병합하고 충돌 해결"),
            ("4. 회귀 검증", "자동 테스트와 실제 브라우저 플레이로 핵심 전투 루프 유지 여부 확인"),
            ("5. 기록", "커밋 이력과 AI 활용 로그에 채택·수정·폐기 판단을 기록"),
        ], [36 * mm, 136 * mm]),
        PageBreak(),
        p("CONTRIBUTION EVIDENCE", "kicker"),
        p("역할별 주요 산출물", "title"),
        table([
            ("영역", "국지민 · 팀장", "박재현"),
            ("핵심 게임", "단일 탄환, 조준·발사·회수 루프, 사수·보스 패턴", "5구역 통합, 압박 단계·위험 보상·상태 규칙 검토"),
            ("기술 안정성", "애니메이션 접점, 생성 맵과 아레나 구성", "연속 충돌, 코너 탈출, 경로 탐색 테스트"),
            ("비주얼", "캐릭터·적·보스 스프라이트, 배경, HUD 개선", "스케일·피격 중심·총구 정렬 QA, 안내 표시 검토"),
            ("품질 보증", "브라우저 연출과 보스 패턴 반복 검증", "스크린샷·영상 재현, 빌드·테스트·콘솔 검증"),
            ("배포·제출", "GitHub Pages와 저장소 구성, 최종 통합", "공개 링크와 제출 문서 검수"),
        ], [40 * mm, 66 * mm, 66 * mm]),
        *section("커밋 이력 기준"),
        p("공개 저장소의 Git 커밋에는 국지민(LibrumLego/kookjimin)과 박재현(JH2205/qkrwo)의 활동명이 기록되어 있다. 역할 표기는 각 커밋의 변경 파일과 실제 작업 내용을 기준으로 정리했다."),
        p("GitHub main 브랜치 커밋 이력: https://github.com/LibrumLego/bullet-reclaimer/commits/main", "small"),
        *section("프로젝트 연락 및 심사"),
        p("저장소는 Public이므로 심사 계정 초대 없이 전체 소스와 커밋 기록을 확인할 수 있다. 팀원 실명, 소속 또는 연락처가 공모전 폼의 별도 필수 항목인 경우 제출 정보와 동일하게 기재한다.", "small"),
    ]
    document = SimpleDocTemplate(str(OUT), pagesize=A4, title="Bullet Reclaimer - Team Introduction", author="LibrumLego Team", leftMargin=19 * mm, rightMargin=19 * mm, topMargin=17 * mm, bottomMargin=19 * mm)
    document.build(story, onFirstPage=footer, onLaterPages=footer)


if __name__ == "__main__":
    register_fonts()
    build()
    print(OUT)
