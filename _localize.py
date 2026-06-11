# -*- coding: utf-8 -*-
import io
p = r"E:/Claude_Projects/2077PPT/公司介绍PPT/_slides.html"
s = io.open(p, encoding="utf-8").read()

# (old, new, expected_count)  —— 保留专有名词: Agent / AI / RAG / LLM / Pro / Robo / 3D / IP / OLED / SLAM / CMS 等
pairs = [
    ("幻影未来 · 公司介绍 / COMPANY PROFILE", "幻影未来 · 公司介绍", 1),
    ("AI AGENT", "AI Agent", 2),
    ("数身智能 · AI INTERACTIVE SOLUTIONS", "数身智能 · AI 智能交互解决方案", 1),
    ("SECTION 01 · 企业介绍", "第一章 · 企业介绍", 1),
    ("WHO WE ARE · 公司定位", "公司定位", 1),
    ("FULL-STACK AI · AGENT + DIGITAL HUMAN", "全栈 AI · Agent + 数字员工", 1),
    ("PAIN POINT → SOLUTION · 部署模式对比", "痛点 → 解决方案 · 部署模式对比", 1),
    ("FULL-STACK CAPABILITY · 全栈自研能力", "全栈自研能力", 1),
    ("01 / AGENT", "01 · Agent", 1),
    ("02 / PLATFORM", "02 · 平台", 1),
    ("03 / AVATAR", "03 · 形象", 1),
    ("04 / HARDWARE", "04 · 硬件", 1),
    ("HONORS & RECOGNITION · 我们的荣誉", "我们的荣誉", 1),
    ("SECTION 02 · 产品介绍", "第二章 · 产品介绍", 1),
    ("PRODUCT PILLARS · 三大产品支柱", "三大产品支柱", 1),
    ("PILLAR 01", "支柱 01", 1),
    ("PILLAR 02", "支柱 02", 1),
    ("PILLAR 03", "支柱 03", 1),
    ("HUANZHEN SERIES · 幻真系列产品", "幻真系列产品", 1),
    ("幻真 PRO", "幻真 Pro", 1),
    ("幻真 ROBO", "幻真 Robo", 1),
    ("PRODUCT MATRIX · 感知—决策—表现 闭环", "产品矩阵 · 感知—决策—表现 闭环", 1),
    ("LAYER 01 · 感知层 传感器", "第一层 · 感知层 传感器", 1),
    ("LAYER 02 · 决策层 Agent", "第二层 · 决策层 Agent", 1),
    ("LAYER 03 · 表现层 虚拟数字员工", "第三层 · 表现层 虚拟数字员工", 1),
    ("3D AVATAR · 虚拟人形象库与 IP 定制", "3D 虚拟人形象库 · IP 定制", 1),
    ("SECTION 03 · 应用场景", "第三章 · 应用场景", 1),
    ("SCENARIOS · 四大落地场景", "四大落地场景", 1),
    ("重点 · FOCUS", "重点场景", 1),
    ("SCENE 02", "场景 02", 1),
    ("SCENE 03", "场景 03", 1),
    ("SCENE 04", "场景 04", 1),
    ("MALL · 商业综合体 ① 趋势与痛点", "商业综合体 ① 趋势与痛点", 1),
    ("MALL · 商业综合体 ② 核心功能", "商业综合体 ② 核心功能", 1),
    ("MALL · 商业综合体 ③ 数据驱动管理", "商业综合体 ③ 数据驱动管理", 1),
    ("DATA-DRIVEN · 科技赋能增长", "数据驱动 · 科技赋能增长", 1),
    ("MALL · 商业综合体 ④ 方案价值与案例", "商业综合体 ④ 方案价值与案例", 1),
    ("PUBLIC SERVICE · 公共服务场景", "公共服务场景", 1),
    ("CULTURE & TOURISM · 文旅场景", "文旅场景", 1),
    ("EXHIBITION · 展厅服务 · 幻真 Robo", "展厅服务 · 幻真 Robo", 1),
    ("SECTION 04 · 竞争优势", "第四章 · 竞争优势", 1),
    ("CORE TECH · 核心技术", "核心技术", 1),
    ("COMPLIANCE & SECURITY · 合规与安全", "合规与安全", 1),
    ("DATA LOOP · 数据价值闭环", "数据价值闭环", 1),
    ("DEPLOYED · 行业落地", "行业落地", 1),
    ("AFTER-SALES · 售后跟踪与保障", "售后跟踪与保障", 1),
    ("— 01 / SUPPORT", "— 01 · 远程支持", 1),
    ("— 02 / TRAINING", "— 02 · 人员培训", 1),
    ("— 03 / WARRANTY", "— 03 · 硬件维保", 1),
    ("— 04 / DATA", "— 04 · 数据安全", 1),
    (">THANK YOU<", ">感谢观看<", 1),
    ("幻影未来 · PHANTOM FUTURE", "幻影未来", 1),
    ("CONTACT · 合作洽询", "合作洽询", 1),
    ("→ 完 · END", "→ 完", 1),
]

for old, new, exp in pairs:
    c = s.count(old)
    assert c == exp, f"[{old}] expected {exp} got {c}"
    s = s.replace(old, new)

io.open(p, "w", encoding="utf-8").write(s)
print("localized OK, pairs:", len(pairs))
