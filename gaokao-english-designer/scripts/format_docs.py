"""
format_docs.py — 标准化排版格式。
用法: python format_docs.py <文件1.docx> [文件2.docx ...]

应用规范：
- A4纸张，页边距上2.5cm下2cm左右2.5cm
- 1.5倍行距，页码居中
- 标题区：方正小标宋简体 小二 居中
- 署名区：楷体_GB2312 三号 居中
- 一级标题：方正小标宋简体 三号 加粗
- 二级标题：黑体 小四 加粗
- 英文正文：Times New Roman 小四 两端对齐
- 英文选项：Times New Roman 小四 左对齐
- 注释/答案：仿宋 小五
- 中文正文：宋体 五号
"""

import re, sys
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

# Font constants
FONT_TITLE = '方正小标宋简体'
FONT_SIGN = '楷体_GB2312'
FONT_H1 = '方正小标宋简体'
FONT_H2 = '黑体'
FONT_EN = 'Times New Roman'
FONT_CN = '宋体'
FONT_NOTE = '仿宋'

SZ_TITLE = Pt(18)      # 小二
SZ_H1 = Pt(16)         # 三号
SZ_H2 = Pt(12)         # 小四
SZ_EN = Pt(12)         # 小四
SZ_CN = Pt(10.5)       # 五号
SZ_NOTE = Pt(9)        # 小五


# Detection helpers
H1_RE = re.compile(r'^[一二三四五六七八九十]、')
OPT_RE = re.compile(r'^[ \t]*[A-G]\.\s')
CN_RE = re.compile(r'[\u4e00-\u9fff]')
NOTE_TAGS = ['【解析】', '【语篇导读】', '【整体设计说明】', '【参考答案】', '【参考文献】']


def is_h1(t): return bool(H1_RE.match(t.strip()))
def is_h2(t): return bool(re.match(r'^Passage\s+[A-F]', t.strip())) or t.strip() == '选项：'
def is_opt(t): return bool(OPT_RE.match(t))
def is_ans(t): return '【答案】' in t
def is_note(t): return any(tag in t for tag in NOTE_TAGS)


def set_font(run, font_name, font_size):
    run.font.name = font_name
    run.font.size = font_size
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = run._element.makeelement(qn('w:rFonts'), {})
        rPr.insert(0, rFonts)
    rFonts.set(qn('w:eastAsia'), font_name)


def fmt(p, font_name, font_size, alignment=WD_ALIGN_PARAGRAPH.LEFT, bold=False):
    p.alignment = alignment
    p.paragraph_format.line_spacing = 1.5
    if not p.runs:
        run = p.add_run(p.text)
        set_font(run, font_name, font_size)
        run.bold = bold
    else:
        for run in p.runs:
            set_font(run, font_name, font_size)
            if bold:
                run.bold = True


def set_page(doc):
    sec = doc.sections[0]
    sec.page_width = Cm(21)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.5)
    sec.bottom_margin = Cm(2)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.5)

    # Footer page number
    for section in doc.sections:
        footer = section.footer
        footer.is_linked_to_previous = False
        for para in footer.paragraphs:
            para.clear()
        p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r1 = p.add_run()
        r1._element.append(r1._element.makeelement(qn('w:fldChar'), {qn('w:fldCharType'): 'begin'}))
        r2 = p.add_run()
        it = r2._element.makeelement(qn('w:instrText'), {})
        it.text = ' PAGE '
        r2._element.append(it)
        r3 = p.add_run()
        r3._element.append(r3._element.makeelement(qn('w:fldChar'), {qn('w:fldCharType'): 'end'}))


def process_file(filepath):
    doc = Document(filepath)
    set_page(doc)
    print(f"  Page set: A4, margins 2.5/2/2.5/2.5, 1.5 line spacing")

    for i, p in enumerate(doc.paragraphs):
        txt = p.text
        s = txt.strip()
        if not s:
            continue

        # Title section
        if i == 0 or i == 1:
            fmt(p, FONT_TITLE, SZ_TITLE, WD_ALIGN_PARAGRAPH.CENTER)
        elif i == 2 or i == 3:
            fmt(p, FONT_SIGN, Pt(16), WD_ALIGN_PARAGRAPH.CENTER)
        elif is_h1(s):
            fmt(p, FONT_H1, SZ_H1, bold=True)
        elif is_h2(s):
            fmt(p, FONT_H2, SZ_H2, bold=True)
        elif is_note(txt):
            fmt(p, FONT_NOTE, SZ_NOTE)
        elif is_ans(txt):
            fmt(p, FONT_NOTE, SZ_NOTE)
        elif is_opt(s):
            fmt(p, FONT_EN, SZ_EN)
        elif bool(CN_RE.search(txt)):
            fmt(p, FONT_CN, SZ_CN)
        else:
            # English body text — justify
            fmt(p, FONT_EN, SZ_EN, WD_ALIGN_PARAGRAPH.JUSTIFY)

    doc.save(filepath)
    print(f"  Saved: {filepath}")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python format_docs.py <文件1.docx> [文件2.docx ...]")
        sys.exit(1)

    for path in sys.argv[1:]:
        print(f"\n=== {path} ===")
        process_file(path)
