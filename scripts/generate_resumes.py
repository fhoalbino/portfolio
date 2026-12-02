from __future__ import annotations

import argparse
import html
import os
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


PT = {
    "locale": "pt",
    "summary_heading": "Resumo profissional",
    "filename": "Fabio_Higor_Curriculo_Full_Stack_PT_BR.pdf",
    "title": "Currículo | Fabio Higor",
    "headline": "Desenvolvedor Full Stack Pleno | Web, Mobile e Integrações",
    "location": "Guaratinguetá, SP | Remoto",
    "summary": (
        "Desenvolvedor Full Stack com experiência em produtos web, mobile e e-commerce. "
        "Atuo da investigação de problemas em produção à entrega de funcionalidades, "
        "integrações e melhorias em sistemas em evolução. Minha trajetória inclui um "
        "marketplace com 12 lojistas, um app usado em 5 escolas e sites com dezenas de "
        "milhares de visitantes mensais."
    ),
    "skills_heading": "Competências",
    "skills": [
        ("Linguagens", "JavaScript, TypeScript, PHP, Python, HTML e CSS"),
        ("Web e mobile", "React, React Native, Node.js, Vite e Tauri"),
        ("E-commerce e CMS", "Nuvemshop, WordPress, WooCommerce, Divi, Elementor, ACF, Meta Box e JetEngine"),
        ("Back-end e integrações", "APIs REST, MySQL, Sankhya, Integrai e Pagar.me"),
        ("Ferramentas", "Docker, Git, Bitbucket, Linux e SSH"),
        ("IA e APIs", "Claude, Codex, Gemini, Ollama e APIs da OpenAI e Anthropic"),
    ],
    "experience_heading": "Experiência profissional",
    "employer": "The One IT | Guaratinguetá, SP | Remoto",
    "employment_dates": "Abr/2023 - Presente",
    "roles": [
        ("Desenvolvedor Full Stack", "Abr/2025 - Presente"),
        ("Estagiário em Desenvolvimento de Software", "Abr/2023 - Mar/2025"),
    ],
    "experience": (
        "Atuação em sistemas legados, investigação de falhas e automações. "
        "Uma entrega estimada em quatro meses foi concluída em cinco semanas."
    ),
    "projects_heading": "Projetos selecionados",
    "projects": [
        (
            "GOSPA MIRA", "Atual",
            "Validação individual de produtos, preços e movimentações de entrada e saída de estoque no fluxo entre Sankhya, Integrai e Nuvemshop. Também atuo em telas de conta, pedidos e endereços, e na navegação responsiva."
        ),
        (
            "Terra Santa / Canção Nova", "Mai/2024 - Jun/2026",
            "Estrutura multilíngue em PT/EN/IT com suporte RTL e correção de bugs nos sites da Canção Nova, que recebem dezenas de milhares de visitantes por mês."
        ),
        (
            "Marketplace Cristo Redentor", "Mai/2023 - 2025",
            "Marketplace licenciado com 12 lojistas, 135 produtos e GMV mensal de cerca de R$ 10 mil; atuação em pagamentos, catálogo e checkout."
        ),
        (
            "Liz App", "Mai/2023 - 2025",
            "App usado em 5 escolas, com 1.500 alunos, 900 responsáveis e 3.500 transações mensais; correção de falhas de login e pagamento e melhorias no tempo de carregamento."
        ),
        (
            "Dominus Comunicação", "Concluído",
            "Desenvolvimento de site institucional do design à implementação, com melhorias de performance, SEO, integrações e automações."
        ),
    ],
    "personal_heading": "Projetos pessoais",
    "personal": [
        (
            "English Video Companion", "Em desenvolvimento",
            "Ferramenta de estudo que transcreve áudio localmente e apoia a tradução e a explicação contextual de trechos de vídeo."
        ),
        (
            "Albion Craft", "Em desenvolvimento",
            "Aplicação para analisar custos, lucro e ROI de craft no Albion Online com dados reais de vendas."
        ),
    ],
    "education_heading": "Formação e idiomas",
    "education": "Tecnólogo em Análise e Desenvolvimento de Sistemas | FATEC Cruzeiro",
    "education_date": "Concluído em 2025",
    "language_heading": "Idiomas",
    "language": "Inglês: intermediário",
}

EN = {
    "locale": "en",
    "summary_heading": "Professional summary",
    "filename": "Fabio_Higor_Resume_Full_Stack_EN.pdf",
    "title": "Resume | Fabio Higor",
    "headline": "Mid-Level Full Stack Developer | Web, Mobile & Integrations",
    "location": "Guaratinguetá, SP, Brazil | Remote",
    "summary": (
        "Mid-level Full Stack Developer experienced in web, mobile and e-commerce products. "
        "I work from production issue investigation to feature delivery, integrations and "
        "improvements to evolving systems. My experience includes a marketplace with 12 "
        "merchants, an app used in 5 schools and websites with tens of thousands of monthly visitors."
    ),
    "skills_heading": "Skills",
    "skills": [
        ("Languages", "JavaScript, TypeScript, PHP, Python, HTML and CSS"),
        ("Web & mobile", "React, React Native, Node.js, Vite and Tauri"),
        ("E-commerce & CMS", "Nuvemshop, WordPress, WooCommerce, Divi, Elementor, ACF, Meta Box and JetEngine"),
        ("Backend & integrations", "REST APIs, MySQL, Sankhya, Integrai and Pagar.me"),
        ("Tools", "Docker, Git, Bitbucket, Linux and SSH"),
        ("AI tools & APIs", "Claude, Codex, Gemini, Ollama, OpenAI APIs and Anthropic APIs"),
    ],
    "experience_heading": "Professional experience",
    "employer": "The One IT | Guaratinguetá, SP | Remote",
    "employment_dates": "Apr 2023 - Present",
    "roles": [
        ("Full Stack Developer", "Apr 2025 - Present"),
        ("Software Development Intern", "Apr 2023 - Mar 2025"),
    ],
    "experience": (
        "Worked on legacy systems, production issue investigation and automation. "
        "A delivery estimated at four months was completed in five weeks."
    ),
    "projects_heading": "Selected projects",
    "projects": [
        (
            "GOSPA MIRA", "Current",
            "Validate products, prices, and inbound and outbound stock movements one item at a time across Sankhya, Integrai and Nuvemshop. Also work on account, order and address pages, and responsive navigation."
        ),
        (
            "Terra Santa / Canção Nova", "May 2024 - Jun 2026",
            "Built multilingual support in Portuguese, English and Italian with RTL, and fixed bugs on Canção Nova websites with tens of thousands of monthly visitors."
        ),
        (
            "Cristo Redentor Marketplace", "May 2023 - 2025",
            "Contributed to a licensed marketplace with 12 merchants, 135 products and around BRL 10k in monthly GMV; worked on payments, catalog and checkout."
        ),
        (
            "Liz App", "May 2023 - 2025",
            "Worked on an app used in 5 schools, with 1,500 students, 900 guardians and 3,500 monthly transactions; fixed login and payment issues and improved load time."
        ),
        (
            "Dominus Comunicação", "Completed",
            "Built an institutional website from design through implementation, with improvements to performance, SEO, integrations and automation."
        ),
    ],
    "personal_heading": "Personal projects",
    "personal": [
        (
            "English Video Companion", "In development",
            "A study tool that transcribes audio locally and supports translation and contextual explanations of video excerpts."
        ),
        (
            "Albion Craft", "In development",
            "An Albion Online crafting analysis app comparing costs, profit and ROI using real sales data."
        ),
    ],
    "education_heading": "Education & language",
    "education": "Technology Degree in Systems Analysis and Development | FATEC Cruzeiro",
    "education_date": "Completed in 2025",
    "language_heading": "Language",
    "language": "English: Intermediate",
}

INK = colors.HexColor("#252525")
MUTED = colors.HexColor("#655E57")
LINE = colors.HexColor("#C9C2B9")
ACCENT = colors.HexColor("#9E472F")
BODY = colors.HexColor("#37332F")


def register_fonts() -> None:
    fonts = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
    regular = fonts / "arial.ttf"
    bold = fonts / "arialbd.ttf"
    if not regular.is_file() or not bold.is_file():
        raise FileNotFoundError("Arial fonts were not found in the Windows Fonts folder.")
    pdfmetrics.registerFont(TTFont("ResumeArial", str(regular)))
    pdfmetrics.registerFont(TTFont("ResumeArial-Bold", str(bold)))
    pdfmetrics.registerFontFamily(
        "ResumeArial",
        normal="ResumeArial",
        bold="ResumeArial-Bold",
        italic="ResumeArial",
        boldItalic="ResumeArial-Bold",
    )


def make_styles():
    return {
        "name": ParagraphStyle(
            "Name", fontName="ResumeArial-Bold", fontSize=23.5, leading=25.5,
            textColor=INK, spaceAfter=1,
        ),
        "headline": ParagraphStyle(
            "Headline", fontName="ResumeArial-Bold", fontSize=11.1, leading=13.2,
            textColor=ACCENT, spaceAfter=3,
        ),
        "meta": ParagraphStyle(
            "Meta", fontName="ResumeArial", fontSize=8.6, leading=10.3,
            textColor=MUTED, spaceAfter=1,
        ),
        "contact": ParagraphStyle(
            "Contact", fontName="ResumeArial", fontSize=8.3, leading=10.2,
            textColor=MUTED,
        ),
        "section": ParagraphStyle(
            "Section", fontName="ResumeArial-Bold", fontSize=9.7, leading=11.4,
            textColor=INK,
        ),
        "body": ParagraphStyle(
            "Body", fontName="ResumeArial", fontSize=9.25, leading=11.6,
            textColor=BODY,
        ),
        "skill": ParagraphStyle(
            "Skill", fontName="ResumeArial", fontSize=8.9, leading=10.8,
            textColor=BODY,
        ),
        "entry": ParagraphStyle(
            "Entry", fontName="ResumeArial-Bold", fontSize=9.4, leading=11,
            textColor=INK,
        ),
        "date": ParagraphStyle(
            "Date", fontName="ResumeArial-Bold", fontSize=8.15, leading=9.8,
            textColor=MUTED, alignment=TA_RIGHT,
        ),
        "role": ParagraphStyle(
            "Role", fontName="ResumeArial-Bold", fontSize=8.85, leading=10.5,
            textColor=INK,
        ),
        "education": ParagraphStyle(
            "Education", fontName="ResumeArial-Bold", fontSize=8.9, leading=10.8,
            textColor=INK,
        ),
        "small": ParagraphStyle(
            "Small", fontName="ResumeArial", fontSize=8.6, leading=10.5,
            textColor=MUTED,
        ),
    }


def para(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(html.escape(text, quote=False), style)


def make_section(title: str, style: ParagraphStyle, width: float) -> Table:
    table = Table([[para(title.upper(), style)]], colWidths=[width])
    table.setStyle(TableStyle([
        ("LINEBELOW", (0, 0), (-1, -1), 0.55, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
    ]))
    return table


def make_row(title: str, date: str, width: float, styles: dict, left_width: float | None = None) -> Table:
    if left_width is None:
        left_width = width - 104
    table = Table(
        [[para(title, styles["entry"]), para(date, styles["date"])]],
        colWidths=[left_width, width - left_width],
        hAlign="LEFT",
    )
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    return table


def contact_paragraph(styles: dict) -> KeepTogether:
    groups = [
        [
            ("mailto:fabiohigdev@gmail.com", "fabiohigdev@gmail.com"),
            ("tel:+5512996496728", "+55 (12) 99649-6728"),
        ],
        [
            ("https://github.com/fhoalbino", "https://github.com/fhoalbino"),
            ("https://www.linkedin.com/in/fhoalbino/", "https://www.linkedin.com/in/fhoalbino/"),
            ("https://fhoalbino.github.io/portfolio/", "https://fhoalbino.github.io/portfolio/"),
        ],
    ]
    paragraphs = []
    for links in groups:
        parts = [
            f'<link href="{html.escape(url, quote=True)}" color="#9E472F">{html.escape(label)}</link>'
            for url, label in links
        ]
        paragraphs.append(Paragraph("  |  ".join(parts), styles["contact"]))
    return KeepTogether(paragraphs)


def build_resume(data: dict, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / data["filename"]
    doc = SimpleDocTemplate(
        str(destination),
        pagesize=A4,
        leftMargin=14 * mm,
        rightMargin=14 * mm,
        topMargin=12 * mm,
        bottomMargin=12 * mm,
        title=data["title"],
        author="Fabio Higor",
        subject=data["headline"],
    )
    styles = make_styles()
    width = doc.width
    content_width = width - 12
    story = [
        para("Fabio Higor", styles["name"]),
        para(data["headline"], styles["headline"]),
        para(data["location"], styles["meta"]),
        contact_paragraph(styles),
        Spacer(1, 4),
    ]

    def section(title: str):
        story.append(Spacer(1, 6))
        story.append(make_section(title, styles["section"], content_width))
        story.append(Spacer(1, 3))

    section(data["summary_heading"])
    story.append(para(data["summary"], styles["body"]))

    section(data["skills_heading"])
    half = content_width / 2
    skill_rows = []
    for index in range(0, len(data["skills"]), 2):
        row = []
        for label, description in data["skills"][index:index + 2]:
            content = f"<b>{html.escape(label)}</b><br/>{html.escape(description)}"
            row.append(Paragraph(content, styles["skill"]))
        skill_rows.append(row)
    skills = Table(skill_rows, colWidths=[half, half], hAlign="LEFT")
    skills.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(skills)

    section(data["experience_heading"])
    story.append(make_row(data["employer"], data["employment_dates"], content_width, styles))
    roles = Table(
        [[para(role, styles["role"]), para(date, styles["date"])] for role, date in data["roles"]],
        colWidths=[content_width - 104, 104],
        hAlign="LEFT",
    )
    roles.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    story.append(roles)
    story.append(Spacer(1, 2))
    story.append(para(data["experience"], styles["body"]))

    section(data["projects_heading"])
    for title, date, description in data["projects"]:
        story.append(KeepTogether([
            make_row(title, date, content_width, styles),
            Spacer(1, 1.5),
            para(description, styles["body"]),
            Spacer(1, 3),
        ]))

    section(data["personal_heading"])
    for title, date, description in data["personal"]:
        story.append(KeepTogether([
            make_row(title, date, content_width, styles),
            Spacer(1, 1.5),
            para(description, styles["body"]),
            Spacer(1, 3),
        ]))

    section(data["education_heading"])
    edu_widths = [content_width * 0.72, content_width * 0.28]
    edu = Table(
        [[
            [para(data["education"], styles["education"]), para(data["education_date"], styles["small"])],
            [para(data["language_heading"], styles["education"]), para(data["language"], styles["small"])],
        ]],
        colWidths=edu_widths,
        hAlign="LEFT",
    )
    edu.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    story.append(edu)

    doc.build(story)
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate the bilingual one-page resumes.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "output" / "pdf",
        help="Directory where the two PDF files will be written.",
    )
    args = parser.parse_args()

    register_fonts()
    for data in (PT, EN):
        output = build_resume(data, args.output_dir)
        print(f"Created {output}")


if __name__ == "__main__":
    main()