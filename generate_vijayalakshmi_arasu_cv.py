"""Generate Vijayalakshmi Arasu's one-page, ATS-friendly CV.

Requires ReportLab (generated with reportlab==5.1.0).
The output PDF is written beside this script.
"""

from __future__ import annotations

from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


OUTPUT_NAME = "Vijayalakshmi_Arasu_Marrow_Medical_Editor_CV.pdf"

PAGE_WIDTH, PAGE_HEIGHT = A4
MARGIN = 0.52 * inch
CONTENT_WIDTH = PAGE_WIDTH - (2 * MARGIN)

NAVY = HexColor("#173B5E")
ACCENT = HexColor("#3E7C83")
CHARCOAL = HexColor("#20282F")
MUTED = HexColor("#56636D")
RULE = HexColor("#B8C8CC")

BODY_SIZE = 10.0
BODY_LEADING = 14.0
ROLE_SIZE = 10.15
SECTION_SIZE = 9.8
SECTION_GAP = 9.5


def register_fonts() -> tuple[str, str]:
    """Register an embeddable professional sans-serif font when available."""
    font_pairs = (
        (
            Path(r"C:\Windows\Fonts\arial.ttf"),
            Path(r"C:\Windows\Fonts\arialbd.ttf"),
            "CVArial",
            "CVArial-Bold",
        ),
        (
            Path("/usr/share/fonts/truetype/msttcorefonts/Arial.ttf"),
            Path("/usr/share/fonts/truetype/msttcorefonts/Arial_Bold.ttf"),
            "CVArial",
            "CVArial-Bold",
        ),
        (
            Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
            Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
            "CVDejaVu",
            "CVDejaVu-Bold",
        ),
    )

    for regular_path, bold_path, regular_name, bold_name in font_pairs:
        if regular_path.exists() and bold_path.exists():
            pdfmetrics.registerFont(TTFont(regular_name, str(regular_path)))
            pdfmetrics.registerFont(TTFont(bold_name, str(bold_path)))
            return regular_name, bold_name

    # Helvetica is a standard PDF font and remains selectable/searchable.
    return "Helvetica", "Helvetica-Bold"


FONT_REGULAR, FONT_BOLD = register_fonts()


def wrap_text(text: str, font_name: str, font_size: float, max_width: float) -> list[str]:
    """Wrap text using rendered font metrics."""
    words = text.split()
    if not words:
        return []

    lines: list[str] = []
    current = words[0]
    for word in words[1:]:
        candidate = f"{current} {word}"
        if pdfmetrics.stringWidth(candidate, font_name, font_size) <= max_width:
            current = candidate
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return lines


def draw_wrapped(
    pdf: canvas.Canvas,
    text: str,
    x: float,
    y: float,
    width: float,
    *,
    font_name: str = FONT_REGULAR,
    font_size: float = BODY_SIZE,
    leading: float = BODY_LEADING,
    color=CHARCOAL,
) -> float:
    """Draw a wrapped paragraph and return the next baseline position."""
    pdf.setFillColor(color)
    pdf.setFont(font_name, font_size)
    for line in wrap_text(text, font_name, font_size, width):
        pdf.drawString(x, y, line)
        y -= leading
    return y


def draw_bullet(pdf: canvas.Canvas, text: str, y: float) -> float:
    """Draw an ATS-safe hyphen bullet with a hanging indent."""
    bullet_indent = 10
    pdf.setFillColor(CHARCOAL)
    pdf.setFont(FONT_REGULAR, BODY_SIZE)
    pdf.drawString(MARGIN + 1, y, "-")
    return draw_wrapped(
        pdf,
        text,
        MARGIN + bullet_indent,
        y,
        CONTENT_WIDTH - bullet_indent,
    )


def draw_section_heading(pdf: canvas.Canvas, title: str, y: float) -> float:
    """Draw a conventional section heading with a subtle divider."""
    pdf.setFillColor(NAVY)
    pdf.setFont(FONT_BOLD, SECTION_SIZE)
    pdf.drawString(MARGIN, y, title.upper())

    title_width = pdfmetrics.stringWidth(title.upper(), FONT_BOLD, SECTION_SIZE)
    line_start = MARGIN + title_width + 12
    if line_start < PAGE_WIDTH - MARGIN:
        pdf.setStrokeColor(RULE)
        pdf.setLineWidth(0.55)
        pdf.line(line_start, y + 2.4, PAGE_WIDTH - MARGIN, y + 2.4)
    return y - 20.5


def draw_role(pdf: canvas.Canvas, text: str, y: float) -> float:
    pdf.setFillColor(NAVY)
    pdf.setFont(FONT_BOLD, ROLE_SIZE)
    pdf.drawString(MARGIN, y, text)
    return y - BODY_LEADING


def build_cv(output_path: Path) -> float:
    """Create the CV and return the final vertical cursor position."""
    pdf = canvas.Canvas(
        str(output_path),
        pagesize=A4,
        pageCompression=1,
        invariant=1,
    )
    pdf.setTitle("Vijayalakshmi Arasu - Medical Editor CV")
    pdf.setAuthor("Vijayalakshmi Arasu")
    pdf.setSubject("Application for Medical Editor at Marrow (DailyRounds)")
    pdf.setCreator("ReportLab")

    # Header (kept in the document body for ATS parsing).
    name_y = PAGE_HEIGHT - MARGIN - 18.5
    pdf.setFillColor(NAVY)
    pdf.setFont(FONT_BOLD, 23.5)
    pdf.drawString(MARGIN, name_y, "Vijayalakshmi Arasu")

    headline_y = name_y - 23.3
    pdf.setFillColor(ACCENT)
    pdf.setFont(FONT_BOLD, 10.6)
    pdf.drawString(
        MARGIN,
        headline_y,
        "MBBS Graduate | Medical Content Writer | Scientific Communication",
    )

    contact_y = headline_y - 17.2
    pdf.setFillColor(MUTED)
    pdf.setFont(FONT_REGULAR, 9.1)
    pdf.drawString(
        MARGIN,
        contact_y,
        "Phone: +91 6379887563 | Email: vijayalakshmiarasu21@gmail.com | "
        "Chennai, Tamil Nadu, India",
    )

    rule_y = contact_y - 13.3
    pdf.setStrokeColor(ACCENT)
    pdf.setLineWidth(1.0)
    pdf.line(MARGIN, rule_y, PAGE_WIDTH - MARGIN, rule_y)

    y = rule_y - 15.1

    # Professional Summary
    y = draw_section_heading(pdf, "Professional Summary", y)
    summary = (
        "MBBS graduate from V.I. Vernadsky Crimean Federal University with a "
        "strong foundation in medical sciences and clinical concepts, and a keen "
        "interest in medical education, academic medical writing, and evidence-based "
        "healthcare. Experienced in social media content creation, scientific "
        "podcasting, and hosting academic conferences. Possesses strong English "
        "communication, presentation, and content development skills, with an "
        "enthusiasm for simplifying complex medical concepts into clear, accurate, "
        "and engaging educational content. Seeking to contribute to Marrow's mission "
        "of improving medical knowledge through high-quality academic content."
    )
    y = draw_wrapped(pdf, summary, MARGIN, y, CONTENT_WIDTH)
    y -= SECTION_GAP

    # Education
    y = draw_section_heading(pdf, "Education", y)
    y = draw_role(
        pdf,
        "Bachelor of Medicine and Bachelor of Surgery (MBBS) | Graduation: July 2026",
        y,
    )
    y = draw_wrapped(
        pdf,
        "V.I. Vernadsky Crimean Federal University (CFU)",
        MARGIN,
        y,
        CONTENT_WIDTH,
    )
    y = draw_wrapped(
        pdf,
        "Compulsory Rotatory Medical Internship (CRRI): Not Yet Started",
        MARGIN,
        y,
        CONTENT_WIDTH,
    )
    y = draw_wrapped(
        pdf,
        "Class XII: 88.4% | Class X: 89.8%",
        MARGIN,
        y,
        CONTENT_WIDTH,
    )
    y -= SECTION_GAP

    # Professional Experience
    y = draw_section_heading(pdf, "Professional Experience", y)
    y = draw_role(
        pdf,
        "Content Writer | The Paw Affair | April 2022 - August 2022",
        y,
    )
    y = draw_bullet(
        pdf,
        "Created engaging social media content tailored to the target audience.",
        y,
    )
    y = draw_bullet(
        pdf,
        "Developed clear, concise, and audience-focused written communication.",
        y,
    )
    y = draw_bullet(
        pdf,
        "Contributed to content development while maintaining consistency and readability.",
        y,
    )
    y -= 2.7
    y = draw_role(pdf, "Summer Practice | Annai Arul Hospital", y)
    y = draw_bullet(
        pdf,
        "Gained practical exposure to the hospital environment and healthcare workflows.",
        y,
    )
    y = draw_bullet(
        pdf,
        "Observed clinical practices and patient-centred healthcare delivery.",
        y,
    )
    y = draw_bullet(
        pdf,
        "Developed familiarity with hospital operations and the clinical environment.",
        y,
    )
    y -= SECTION_GAP

    # Academic and Scientific Engagement
    y = draw_section_heading(pdf, "Academic & Scientific Engagement", y)
    y = draw_role(pdf, "Scientific Community - College Activities", y)
    y = draw_bullet(
        pdf,
        "Participated in podcasting initiatives focused on scientific communication.",
        y,
    )
    y = draw_bullet(
        pdf,
        "Hosted scientific conferences and academic events at college.",
        y,
    )
    y = draw_bullet(
        pdf,
        "Facilitated communication between speakers and audiences during academic events.",
        y,
    )
    y = draw_bullet(
        pdf,
        "Developed public-speaking, presentation, and scientific communication skills.",
        y,
    )
    y -= SECTION_GAP

    # Skills
    y = draw_section_heading(pdf, "Skills", y)
    skills = (
        "Medical Sciences and Clinical Concepts; Medical Content Development; "
        "Academic Medical Writing and Content Editing; Medical Education; Scientific "
        "Communication; Research and Information Interpretation; Content Review and "
        "Quality Improvement; Social Media Content Creation; English Communication; "
        "Public Speaking and Presentation"
    )
    y = draw_wrapped(pdf, skills, MARGIN, y, CONTENT_WIDTH)
    y -= SECTION_GAP

    # Extracurricular Activities
    y = draw_section_heading(pdf, "Extracurricular Activities", y)
    y = draw_role(pdf, "Acrobatic Rock 'n' Roll - Athlete", y)
    y = draw_wrapped(
        pdf,
        "Developed discipline, teamwork, coordination, and performance skills through "
        "athletic participation.",
        MARGIN,
        y,
        CONTENT_WIDTH,
    )
    y -= SECTION_GAP

    # Additional Information
    y = draw_section_heading(pdf, "Additional Information", y)
    y = draw_wrapped(
        pdf,
        "Location: Chennai, Tamil Nadu | Availability: Immediate | Work Commitment: "
        "Available for a minimum of four months",
        MARGIN,
        y,
        CONTENT_WIDTH,
    )

    if y < MARGIN:
        raise RuntimeError(
            f"Content overflowed the page: final cursor {y:.1f} pt, "
            f"bottom margin {MARGIN:.1f} pt."
        )

    pdf.showPage()
    pdf.save()
    return y


if __name__ == "__main__":
    destination = Path(__file__).resolve().with_name(OUTPUT_NAME)
    final_y = build_cv(destination)
    print(f"Created: {destination}")
    print(f"Final content cursor: {final_y:.1f} pt (bottom margin: {MARGIN:.1f} pt)")
