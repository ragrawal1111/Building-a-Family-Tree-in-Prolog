"""
Script to generate Assignment 8 Report as a .docx file.
Matches the style/format of Assignment 6/7 submissions.

Usage:
    pip install python-docx   (if not already installed)
    python generate_report.py

Before running, place your screenshot in the same directory:
    prolog_output.png
"""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

doc = Document()

# Set default font
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
style.paragraph_format.line_spacing = 2.0
style.paragraph_format.space_after = Pt(0)

# Set margins
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def add_heading_styled(text, level=1):
    heading = doc.add_heading(text, level=level)
    if level == 1:
        heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in heading.runs:
        run.font.color.rgb = RGBColor(0, 0, 0)
        run.font.name = 'Times New Roman'
    return heading


def add_body(text):
    p = doc.add_paragraph(text)
    p.paragraph_format.first_line_indent = Inches(0.5)
    return p


def add_code(text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)
    return p


def add_screenshot(filename, caption):
    img_path = os.path.join(BASE_DIR, filename)
    candidates = [img_path]
    for ext in ['.png', '.jpg', '.jpeg', '.PNG', '.JPG']:
        base = os.path.splitext(img_path)[0]
        candidates.append(base + ext)

    added = False
    for path in candidates:
        if os.path.exists(path):
            h2 = doc.add_heading(caption, level=2)
            for run in h2.runs:
                run.font.color.rgb = RGBColor(0, 0, 0)
                run.font.name = 'Times New Roman'
            doc.add_picture(path, width=Inches(5.5))
            last_paragraph = doc.paragraphs[-1]
            last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            added = True
            print(f"  Added screenshot: {path}")
            break

    if not added:
        print(f"  WARNING: Screenshot not found: {filename} - skipping")


# ============ TITLE PAGE ============
for _ in range(5):
    doc.add_paragraph('')

title_lines = [
    'Assignment 8',
    'Building a Family Tree in Prolog',
]
for line in title_lines:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(line)
    run.bold = True
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14) if line == 'Assignment 8' else Pt(13)

info_lines = [
    'Rajiv Agrawal',
    'Advanced Programming Languages (MSCS-632-A01)',
    'Jay Thom',
    '02/25/2026',
]
for line in info_lines:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(line)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

doc.add_page_break()

# ============ INTRODUCTION ============
add_heading_styled('Introduction')
add_body(
    'This assignment implements a Family Tree Program in Prolog that represents relationships between '
    'family members using logical facts and rules. The program demonstrates core features of logic '
    'programming: declarative fact definitions, rule-based inference, pattern matching, and recursive '
    'queries. By encoding a multi-generational family tree, the program allows users to query direct '
    'and indirect relationships such as parent, grandparent, sibling, cousin, ancestor, and descendant '
    'without writing explicit search algorithms.'
)

# ============ DEFINING BASIC RELATIONSHIPS ============
add_heading_styled('Defining Basic Relationships')
add_body(
    'The foundation of the family tree consists of Prolog facts that assert gender and parentage. '
    'Gender is represented with male/1 and female/1 predicates (e.g., male(john), female(mary)), and '
    'parent-child relationships are represented with parent/2 predicates (e.g., parent(john, robert), '
    'meaning John is a parent of Robert). These facts form the knowledge base from which all derived '
    'relationships are inferred. The family spans four generations: John and Mary at the top, their '
    'children Robert, Susan, and David in the second generation, grandchildren Michael, Sarah, James, '
    'Emily, Jessica, and Daniel in the third, and great-grandchildren Matthew, Olivia, and Andrew in '
    'the fourth.'
)
add_body(
    'A key design decision was to use a single parent/2 predicate rather than separate mother/2 and '
    'father/2 facts. This keeps the fact base minimal and avoids redundancy. The father/2 and mother/2 '
    'relationships are then derived as rules that combine parent/2 with male/1 or female/1, '
    'demonstrating how Prolog can infer new knowledge from a small set of base facts.'
)

# ============ IMPLEMENTING DERIVED RELATIONSHIPS ============
add_heading_styled('Implementing Derived Relationships Using Rules')
add_body(
    'Derived relationships are expressed as Prolog rules that combine existing predicates through '
    'logical conjunction. The grandparent/2 rule chains two parent/2 calls: grandparent(X, Y) holds '
    'if there exists an intermediate person Z such that parent(X, Z) and parent(Z, Y). The sibling/2 '
    'rule states that X and Y are siblings if they share a common parent Z and X \\= Y to prevent a '
    'person from being considered their own sibling. The cousin/2 rule builds on sibling/2: X and Y '
    'are cousins if their respective parents PX and PY are siblings.'
)
add_body(
    'Additional rules were implemented for completeness: brother/2 and sister/2 combine sibling/2 '
    'with gender, uncle/2 and aunt/2 combine brother/2 or sister/2 with parent/2, and son/2 and '
    'daughter/2 combine child/2 with gender. Each rule is a concise logical statement, highlighting '
    'how Prolog allows complex relationships to be built compositionally from simpler ones without '
    'any procedural control flow.'
)

# ============ RECURSIVE LOGIC ============
add_heading_styled('Recursive Logic')
add_body(
    'The ancestor/2 and descendant/2 predicates use recursion to traverse the family tree to arbitrary '
    'depth. The ancestor/2 rule has two clauses: a base case where ancestor(X, Y) holds if parent(X, Y), '
    'and a recursive case where ancestor(X, Y) holds if parent(X, Z) and ancestor(Z, Y). This allows '
    'Prolog to find all ancestors regardless of how many generations separate them. The descendant/2 '
    'predicate mirrors this logic in the opposite direction.'
)
add_body(
    'One challenge with recursion in Prolog is the risk of infinite loops if clauses are ordered '
    'incorrectly. Placing the base case before the recursive case ensures that Prolog reaches a '
    'termination condition. Additionally, left recursion (where the recursive call appears as the first '
    'goal in the body) can cause infinite descent, so the recursive rules are structured with parent/2 '
    'as the first goal, which grounds the variable Z before the recursive call to ancestor/2 or '
    'descendant/2.'
)

# ============ CHALLENGES ============
add_heading_styled('Challenges and Observations')
add_body(
    'The most significant challenge was handling duplicate results. Because both parents contribute to '
    'the sibling relationship, querying sibling(X, robert) returns each sibling twice (once through '
    'the father and once through the mother). Prolog does not deduplicate results by default; the user '
    'must use setof/3 or findall/3 with sort/2 to obtain unique answers. This behavior is inherent to '
    'Prolog\'s backtracking search and differs from SQL\'s DISTINCT or Python\'s set.'
)
add_body(
    'Another observation is that Prolog\'s pattern matching makes queries remarkably expressive. Asking '
    '"Who are John\'s grandchildren?" is simply grandchild(X, john), and Prolog returns all bindings of '
    'X that satisfy the rule. There is no need to write loops, conditionals, or data structure traversals. '
    'This declarative style is powerful for relationship-heavy domains but requires careful rule design '
    'to avoid performance pitfalls with large knowledge bases.'
)

# ============ CONCLUSION ============
add_heading_styled('Conclusion')
add_body(
    'Building a family tree in Prolog demonstrated the strengths of logic programming: facts and rules '
    'provide a natural vocabulary for expressing relationships, unification and backtracking automate '
    'the search for answers, and recursion enables queries over arbitrarily deep hierarchies. The '
    'resulting program is concise — approximately 160 lines including comments — yet supports a rich '
    'set of relationship queries. The exercise reinforced that choosing the right paradigm for the '
    'problem domain can dramatically simplify implementation compared to imperative or object-oriented '
    'approaches.'
)

# ============ REFERENCES ============
add_heading_styled('References')

refs = [
    'Bratko, I. (2012). Prolog programming for artificial intelligence (4th ed.). Addison-Wesley.',
    'Clocksin, W. F., & Mellish, C. S. (2003). Programming in Prolog: Using the ISO standard (5th ed.). Springer.',
    'Sterling, L., & Shapiro, E. Y. (1994). The art of Prolog: Advanced programming techniques (2nd ed.). MIT Press.',
]

for ref in refs:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    run = p.add_run(ref)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

# ============ GITHUB REPOSITORY ============
doc.add_paragraph('')
add_heading_styled('GitHub Repository')
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('https://github.com/ragrawal1111/Building-a-Family-Tree-in-Prolog.git')
run.font.name = 'Times New Roman'
run.font.size = Pt(12)

# ============ PROLOG CODE ============
doc.add_page_break()
add_heading_styled('Appendix A: Prolog Source Code')

# Read the prolog source file
prolog_path = os.path.join(BASE_DIR, 'family_tree.pl')
with open(prolog_path, 'r') as f:
    prolog_code = f.read()

add_code(prolog_code)

# ============ SAMPLE QUERIES AND OUTPUT ============
doc.add_page_break()
add_heading_styled('Appendix B: Sample Queries and Expected Output')

h2 = doc.add_heading('How to Run', level=2)
for run in h2.runs:
    run.font.color.rgb = RGBColor(0, 0, 0)
    run.font.name = 'Times New Roman'

add_code('swipl family_tree.pl')

queries = [
    {
        'title': 'Query 1: Who are the children of John?',
        'query': '?- child(X, john).',
        'output': 'X = robert ;\nX = susan ;\nX = david.'
    },
    {
        'title': 'Query 2: Who are the siblings of Robert?',
        'query': '?- sibling(X, robert).',
        'output': 'X = susan ;\nX = david ;\nX = susan ;\nX = david.'
    },
    {
        'title': 'Query 3: Is James a cousin of Michael?',
        'query': '?- cousin(james, michael).',
        'output': 'true.'
    },
    {
        'title': 'Query 4: Who are the grandchildren of John?',
        'query': '?- grandchild(X, john).',
        'output': 'X = michael ;\nX = sarah ;\nX = james ;\nX = emily ;\nX = jessica ;\nX = daniel.'
    },
    {
        'title': 'Query 5: Who is the grandmother of Sarah?',
        'query': '?- grandmother(X, sarah).',
        'output': 'X = mary.'
    },
    {
        'title': 'Query 6: Who are all the descendants of John? (Recursive)',
        'query': '?- descendant(X, john).',
        'output': ('X = robert ;\nX = susan ;\nX = david ;\n'
                   'X = michael ;\nX = sarah ;\nX = james ;\n'
                   'X = emily ;\nX = jessica ;\nX = daniel ;\n'
                   'X = matthew ;\nX = olivia ;\nX = andrew.')
    },
    {
        'title': 'Query 7: Is John an ancestor of Matthew? (Recursive)',
        'query': '?- ancestor(john, matthew).',
        'output': 'true.'
    },
    {
        'title': 'Query 8: Who is the uncle of Michael?',
        'query': '?- uncle(X, michael).',
        'output': 'X = david.'
    },
    {
        'title': 'Query 9: Who is the aunt of James?',
        'query': '?- aunt(X, james).',
        'output': 'X = sarah is not an aunt — no result for aunt(X, james)\nbecause Susan\'s siblings are Robert and David (both male).\n\nTrying: ?- uncle(X, james).\nX = robert ;\nX = david.'
    },
    {
        'title': 'Query 10: Who are the cousins of Jessica?',
        'query': '?- cousin(X, jessica).',
        'output': 'X = michael ;\nX = sarah ;\nX = james ;\nX = emily.'
    },
]

for q in queries:
    h2 = doc.add_heading(q['title'], level=2)
    for run in h2.runs:
        run.font.color.rgb = RGBColor(0, 0, 0)
        run.font.name = 'Times New Roman'
    add_code(q['query'] + '\n\n' + q['output'])

# ============ SCREENSHOT ============
doc.add_page_break()
add_heading_styled('Appendix C: Prolog Output Screenshots')

add_screenshot('success1_3.png', 'Queries 1-3: Children, Siblings, and Cousins')
add_screenshot('success4-6.png', 'Queries 4-6: Grandchildren, Grandmother, and Descendants')
add_screenshot('success_7-9.png', 'Queries 7-9: Ancestor, Uncle, and Cousins')

# ============ SAVE ============
output_path = os.path.join(BASE_DIR, 'Assignment8_Report.docx')
doc.save(output_path)
print(f'\nReport saved to: {output_path}')
