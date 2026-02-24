#!/usr/bin/env python3
"""
md-to-html.py — Convert resume markdown to structured HTML for PDF generation.

Parses the flat bold-text markdown structure used in Obsidian and generates
semantic HTML with proper classes for CSS styling (two-column job headers,
purple section heads, etc.).

Usage: python3 md-to-html.py <input.md> [style.css]
"""

import os
import re
import sys


def inline_md(text):
    """Convert inline markdown formatting to HTML."""
    # Links: [text](url)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', text)
    # Bold: **text**
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    # Italic: _text_
    text = re.sub(r'(?<![/\w])_([^_]+)_(?!\w)', r'<em>\1</em>', text)
    # Strip trailing whitespace / line-break markers
    text = text.rstrip().rstrip('\\').rstrip()
    return text


def strip_frontmatter(lines):
    """Remove YAML frontmatter (--- ... ---) from the start."""
    if lines and lines[0].strip() == '---':
        for i in range(1, len(lines)):
            if lines[i].strip() == '---':
                return lines[i + 1:]
    return lines


def is_section_header(line):
    """Check if a line is a standalone bold section header like **Technical Skills**."""
    return bool(re.match(r'^\*\*[^*]+\*\*\s*$', line.strip()))


def get_section_name(line):
    """Extract section name from **Section Name**."""
    m = re.match(r'^\*\*([^*]+)\*\*\s*$', line.strip())
    return m.group(1) if m else None


def is_job_title_line(line):
    """Check if line matches **Job Title** Dates pattern."""
    return bool(re.match(r'^\*\*[^*]+\*\*\s+\S', line.strip()))


def is_company_line(line):
    """Check if line matches _Company — Description_ Location pattern."""
    return bool(re.match(r'^_[^_]+_', line.strip()))


def is_bullet(line):
    """Check if line is a bullet point."""
    return line.strip().startswith('- ')


KNOWN_SECTIONS = [
    'Technical Skills', 'Professional Experience', 'Education',
    'Projects', 'Skills', 'Summary', 'Certifications',
]


def parse_resume(md_text):
    """Parse resume markdown and return structured HTML."""
    lines = md_text.split('\n')
    lines = strip_frontmatter(lines)

    # Strip leading empty lines
    while lines and not lines[0].strip():
        lines.pop(0)

    parts = []
    i = 0

    # === HEADER: Name + Contact ===
    if i < len(lines) and re.match(r'^\*\*[^*]+\*\*\s*$', lines[i].strip()):
        name = re.match(r'^\*\*([^*]+)\*\*', lines[i].strip()).group(1)
        parts.append('<header>')
        parts.append(f'  <h1>{name}</h1>')
        i += 1
        # Contact line (next non-empty line that isn't a section header)
        while i < len(lines) and not lines[i].strip():
            i += 1
        if i < len(lines) and not is_section_header(lines[i]):
            contact = inline_md(lines[i].strip())
            parts.append(f'  <p class="contact">{contact}</p>')
            i += 1
        parts.append('</header>')

    # === BODY SECTIONS ===
    while i < len(lines):
        line = lines[i].strip()

        if not line:
            i += 1
            continue

        # Detect section header
        if is_section_header(lines[i]):
            section_name = get_section_name(lines[i])
            i += 1

            if section_name == 'Technical Skills':
                parts.append('<section class="skills">')
                parts.append(f'  <h2>{section_name}</h2>')
                i = parse_skills(lines, i, parts)
                parts.append('</section>')

            elif section_name == 'Professional Experience':
                parts.append('<section class="experience">')
                parts.append(f'  <h2>{section_name}</h2>')
                i = parse_experience(lines, i, parts)
                parts.append('</section>')

            elif section_name == 'Education':
                parts.append('<section class="education">')
                parts.append(f'  <h2>{section_name}</h2>')
                i = parse_education(lines, i, parts)
                parts.append('</section>')

            else:
                # Generic section
                parts.append(f'<section>')
                parts.append(f'  <h2>{section_name}</h2>')
                while i < len(lines) and lines[i].strip() and not is_section_header(lines[i]):
                    parts.append(f'  <p>{inline_md(lines[i].strip())}</p>')
                    i += 1
                parts.append('</section>')
        else:
            i += 1

    return '\n'.join(parts)


def parse_skills(lines, i, parts):
    """Parse technical skills lines until next section."""
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if is_section_header(lines[i]):
            break
        # Skill line — strip trailing double-space line breaks
        clean = line.rstrip()
        if clean.endswith('  '):
            clean = clean[:-2]
        parts.append(f'  <p class="skill-line">{inline_md(clean)}</p>')
        i += 1
    return i


def parse_experience(lines, i, parts):
    """Parse job entries until next section."""
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        # Check for next section header
        if is_section_header(lines[i]):
            sn = get_section_name(lines[i])
            if sn in KNOWN_SECTIONS and sn != 'Professional Experience':
                break

        # Job title line: **Title** Dates
        if is_job_title_line(lines[i]) and not is_bullet(lines[i]):
            m = re.match(r'^\*\*([^*]+)\*\*\s+(.+)$', line)
            if m:
                title = m.group(1)
                dates = m.group(2)
                # Parse optional company line before emitting HTML
                company = ''
                location = ''
                i += 1
                if i < len(lines) and is_company_line(lines[i]):
                    cline = lines[i].strip()
                    cm = re.match(r'^_([^_]+)_\s*(.*)$', cline)
                    if cm:
                        company = cm.group(1)
                        location = cm.group(2).strip()
                    i += 1

                parts.append('  <div class="job">')
                # Title + dates row
                parts.append('    <table class="job-header"><tr>')
                parts.append(f'      <td class="job-title">{title}</td>')
                parts.append(f'      <td class="job-dates">{dates}</td>')
                parts.append('    </tr></table>')
                # Company + location row
                if company:
                    parts.append('    <table class="job-company"><tr>')
                    parts.append(f'      <td class="company">{company}</td>')
                    parts.append(f'      <td class="location">{location}</td>')
                    parts.append('    </tr></table>')

                # Skip blank lines before bullets
                while i < len(lines) and not lines[i].strip():
                    i += 1

                # Bullet points
                if i < len(lines) and is_bullet(lines[i]):
                    parts.append('    <ul>')
                    while i < len(lines) and is_bullet(lines[i]):
                        bullet_text = lines[i].strip()[2:]  # strip "- "
                        parts.append(f'      <li>{inline_md(bullet_text)}</li>')
                        i += 1
                    parts.append('    </ul>')

                parts.append('  </div>')
                continue

        i += 1
    return i


# Month names for date detection in education lines
MONTHS = r'(?:January|February|March|April|May|June|July|August|September|October|November|December)'
DATE_RANGE = rf'{MONTHS}\s+\d{{4}}\s*[—–\-]\s*{MONTHS}\s+\d{{4}}'


def parse_education(lines, i, parts):
    """Parse education entries until end or next section."""
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if is_section_header(lines[i]):
            sn = get_section_name(lines[i])
            if sn in KNOWN_SECTIONS and sn != 'Education':
                break

        # Education line: **School** — Program Dates
        edu_match = re.match(
            rf'^\*\*([^*]+)\*\*\s*[—–\-]\s*(.+?)\s+({DATE_RANGE})$',
            line
        )
        if edu_match:
            school = edu_match.group(1)
            program = edu_match.group(2)
            dates = edu_match.group(3)
            parts.append('  <div class="edu-entry">')
            parts.append('    <table class="edu-header"><tr>')
            parts.append(f'      <td class="school">{school}</td>')
            parts.append(f'      <td class="edu-dates">{dates}</td>')
            parts.append('    </tr></table>')
            parts.append(f'    <p class="program">{program}</p>')
            parts.append('  </div>')
            i += 1
            continue

        # Fallback: any other education line
        parts.append(f'  <p>{inline_md(line)}</p>')
        i += 1

    return i


def main():
    if len(sys.argv) < 2:
        print("Usage: md-to-html.py <input.md> [style.css] [--preview]", file=sys.stderr)
        sys.exit(1)

    args = sys.argv[1:]
    preview_mode = '--preview' in args
    args = [a for a in args if a != '--preview']

    with open(args[0], 'r', encoding='utf-8') as f:
        md_text = f.read()

    body_html = parse_resume(md_text)

    # Optional CSS file as second arg
    css = ''
    if len(args) > 1:
        with open(args[1], 'r', encoding='utf-8') as f:
            css = f.read()

    # Preview shell: simulates letter-sized page with margins matching wkhtmltopdf
    preview_css = """
    body { background: #e8e8e8; margin: 0; padding: 30px 0; }
    .page {
      width: 816px; /* 8.5in at 96dpi */
      min-height: 1056px; /* 11in at 96dpi */
      margin: 0 auto;
      background: #fff;
      box-shadow: 0 4px 24px rgba(0,0,0,0.18);
      padding: 53px 53px; /* ~14mm at 96dpi */
      box-sizing: border-box;
    }
    """ if preview_mode else ""

    body_open  = '<div class="page">' if preview_mode else ''
    body_close = '</div>' if preview_mode else ''

    # Build local @font-face block — wkhtmltopdf can't load Google Fonts over network
    # Uses static weight TTFs (variable fonts not supported by wkhtmltopdf WebKit)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    fonts_dir = os.path.normpath(os.path.join(script_dir, '..', 'fonts'))
    font_weights = [
        ('Nunito-Regular.ttf',   400),
        ('Nunito-Medium.ttf',    500),
        ('Nunito-SemiBold.ttf',  600),
        ('Nunito-Bold.ttf',      700),
        ('Nunito-ExtraBold.ttf', 800),
    ]
    font_face_blocks = []
    for filename, weight in font_weights:
        path = os.path.join(fonts_dir, filename)
        if os.path.exists(path):
            # file:/// URI scheme required by wkhtmltopdf 0.12.6 for local fonts
            file_uri = 'file://' + path  # path is absolute, so file:///abs/path
            font_face_blocks.append(f"""@font-face {{
  font-family: 'Nunito';
  src: url('{file_uri}') format('truetype');
  font-weight: {weight};
  font-style: normal;
}}""")
    font_face = '\n'.join(font_face_blocks)

    # Extract name for <title> from the first h1 in body_html
    import re as _re
    title_match = _re.search(r'<h1[^>]*>(.*?)</h1>', body_html)
    title = title_match.group(1) if title_match else 'Resume'
    # Strip any HTML tags from title
    title = _re.sub(r'<[^>]+>', '', title)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{title}</title>
  <style>
{font_face}
{css}
{preview_css}
  </style>
</head>
<body>
{body_open}
{body_html}
{body_close}
</body>
</html>"""

    print(html)


if __name__ == '__main__':
    main()
