import sys; sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc = Document(r'F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(2).docx')

search_texts = [
    '选择Python作为后端主要开发语言',
    'Flask承担了Web服务器和应用层的核心角色',
    'MySQL兼容标准SQL语法',
    'Bootstrap是由Twitter团队开发',
    '系统采用RESTful API设计风格',
    'TF-IDF结合余弦相似度',
    '从技术、经济和操作三个维度',
    '大部分学术研究侧重于算法',
    'Ricci等人',
    '刘建国等人',
    '赵鑫等人',
]

for st in search_texts:
    found = False
    for i, p in enumerate(doc.paragraphs):
        if st in p.text:
            print(f"FOUND [{i}]: '{st}' → '{p.text.strip()[:60]}...'")
            found = True
            break
    if not found:
        print(f"NOT FOUND: '{st}'")
        # Check each run
        for i, p in enumerate(doc.paragraphs):
            full = ''.join(r.text for r in p.runs)
            if st in full:
                print(f"  FOUND IN RUNS [{i}]: '{full[:60]}...'")
                print(f"  Runs: {[r.text[:30] for r in p.runs]}")
                break

print("\n\n=== Checking paragraph text encoding ===")
for i in [128, 131, 133, 137, 140, 153, 190, 102, 103, 106]:
    p = doc.paragraphs[i]
    text = p.text
    runs_text = ''.join(r.text for r in p.runs)
    match = text == runs_text
    print(f"[{i}] p.text == runs: {match} | p.text[:60]: '{text[:60]}'")
    if not match:
        print(f"       runs[:60]: '{runs_text[:60]}'")
