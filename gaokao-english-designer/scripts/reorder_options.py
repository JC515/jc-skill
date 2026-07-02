"""
reorder_options.py — 检查并修正4篇阅读理解的选项分布。
用法: python reorder_options.py <学生版.docx> <教师版.docx>
只调整选项顺序（不改变内容），同步更新教师版答案和解析中的字母引用。
"""

import re, sys
from docx import Document


def find_para(doc, text, start=0):
    for i in range(start, len(doc.paragraphs)):
        if text in doc.paragraphs[i].text:
            return i
    return -1


def find_options(doc, q_idx):
    """Return [(idx, letter, content), ...] for 4 options after question."""
    opts = []
    for i in range(q_idx + 1, min(q_idx + 8, len(doc.paragraphs))):
        m = re.match(r'^[ \t]*([A-D])\.\s*(.*)', doc.paragraphs[i].text)
        if m:
            opts.append((i, m.group(1), m.group(2)))
        if len(opts) == 4:
            break
    return opts


def reorder_question(doc, question_text, new_correct_letter, orig_correct_letter):
    """
    Reorder options for a question.
    - question_text: unique text snippet to find the question paragraph
    - new_correct_letter: where to move the correct answer (A/B/C/D)
    - orig_correct_letter: current correct answer letter
    """
    q_idx = find_para(doc, question_text)
    if q_idx < 0:
        print(f"  ERROR: Cannot find question: '{question_text[:40]}'")
        return False

    opts = find_options(doc, q_idx)
    if len(opts) != 4:
        print(f"  ERROR: Found {len(opts)} options at P{q_idx}")
        return False

    current_order = [o[1] for o in opts]
    options_text = {o[1]: o[2] for o in opts}

    # Build permutation: new_label -> original_label
    new_order = {}
    other_letters = [l for l in ['A','B','C','D'] if l != new_correct_letter]
    other_orig = [l for l in ['A','B','C','D'] if l != orig_correct_letter]
    new_order[new_correct_letter] = orig_correct_letter
    for nl, ol in zip(other_letters, other_orig):
        new_order[nl] = ol

    # Update paragraph texts
    for new_l, orig_l in new_order.items():
        opt_text = options_text[orig_l]
        old_text = doc.paragraphs[opts[current_order.index(orig_l)][0]].text
        leading = re.match(r'^([ \t]*)', old_text).group(1)
        new_text = f"{leading}{new_l}. {opt_text}"
        doc.paragraphs[opts[current_order.index(orig_l)][0]].text = new_text

    # Update 【答案】in teacher version
    for i in range(q_idx + 1, min(q_idx + 8, len(doc.paragraphs))):
        if '【答案】' in doc.paragraphs[i].text:
            doc.paragraphs[i].text = re.sub(
                r'【答案】[A-D]', f'【答案】{new_correct_letter}',
                doc.paragraphs[i].text
            )
            break

    return True


def fix_parsed_ref(doc, old_ref, new_ref):
    """Fix letter reference in 解析 text (e.g. 'B项->A项')."""
    for i, p in enumerate(doc.paragraphs):
        if old_ref in p.text and '【解析】' in p.text:
            p.text = p.text.replace(old_ref, new_ref)
            print(f"  Fixed解析 P{i}: {old_ref} -> {new_ref}")


def analyze_distribution(doc):
    """Extract answer distribution for 4 reading passages."""
    current_passage = None
    answers = {'A': [], 'B': [], 'C': [], 'D': []}

    for i, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        if 'Passage A' in txt or 'A篇' in txt:
            current_passage = 'A'
        elif 'Passage B' in txt or 'B篇' in txt:
            current_passage = 'B'
        elif 'Passage C' in txt or 'C篇' in txt:
            current_passage = 'C'
        elif 'Passage D' in txt or 'D篇' in txt:
            current_passage = 'D'
        elif txt.startswith('五、') or txt.startswith('六、'):
            current_passage = None
        if txt.startswith('【答案】') and current_passage:
            answers[current_passage].append(txt.replace('【答案】', '').strip())

    for p, ans in answers.items():
        counts = {l: ans.count(l) for l in ['A','B','C','D']}
        status = '✅' if len(set(ans)) == 4 else ('⚠️' if max(counts.values()) <= 2 else '❌')
        print(f"  Passage {p}: {ans}  A={counts['A']} B={counts['B']} C={counts['C']} D={counts['D']}  {status}")

    return answers


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Usage: python reorder_options.py 学生版.docx 教师版.docx")
        sys.exit(1)

    student_path = sys.argv[1]
    teacher_path = sys.argv[2]

    print("=== 选项分布分析 ===")
    doc_t = Document(teacher_path)
    analyze_distribution(doc_t)

    print("\n=== 开始修正（示例：仅展示方案，请根据实际分析结果调整） ===")
    print("注：以下为工作流的示例规则，每篇题的修正方案需根据实际分析结果制定。")
