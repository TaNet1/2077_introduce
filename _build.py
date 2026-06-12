# -*- coding: utf-8 -*-
import io, sys
base = r"E:/Claude_Projects/2077PPT/公司介绍PPT/"
tpl = io.open(base+"_template.html", encoding="utf-8").read()
slides = io.open(base+"_slides.html", encoding="utf-8").read()

EXTRA_CSS = r"""
  /* ============ 公司介绍 deck · 专用补充类 ============ */
  .img-ph{border:1.5px dashed var(--border-strong);background:var(--grey-1);
    display:flex;flex-direction:column;align-items:center;justify-content:center;
    gap:1vh;text-align:center;padding:2.4vh 1.4vw;color:var(--text-helper);width:100%}
  .img-ph i,.img-ph .lucide{width:2.6vw;height:2.6vw;stroke-width:1.3;opacity:.9}
  .img-ph .ph-t{font-family:var(--mono);font-size:max(13px,.82vw);letter-spacing:.18em;text-transform:uppercase}
  .img-ph .ph-d{font-family:var(--sans),var(--sans-zh);font-size:max(14px,.92vw);line-height:1.5;opacity:.85;max-width:30ch}
  .img-ph.r-16x10{aspect-ratio:16/10}
  .img-ph.r-21x9{aspect-ratio:21/9}
  .img-ph.r-4x3{aspect-ratio:4/3}
  .img-ph.r-3x4{aspect-ratio:3/4;max-height:60vh}
  .img-ph.r-1x1{aspect-ratio:1/1}

  .kv{display:flex;gap:.9vw;align-items:flex-start}
  .kv > i,.kv > .lucide{width:1.7vw;height:1.7vw;stroke-width:1.4;color:var(--accent);flex-shrink:0;margin-top:.3vh}
  .kv.on-dark > i,.kv.on-dark > .lucide{color:var(--accent-bright)}

  .b-list{list-style:none;display:flex;flex-direction:column;gap:.9vh;margin-top:.4vh}
  .b-list li{font-family:var(--sans),var(--sans-zh);font-size:max(15px,.92vw);line-height:1.5;color:var(--text-secondary);padding-left:1.4em;position:relative}
  .b-list li::before{content:"";position:absolute;left:0;top:.62em;width:.6em;height:1px;background:var(--accent)}

  .pain{display:flex;flex-direction:column;gap:.6vh;padding:1.8vh 1.2vw;background:var(--paper);border-top:2px solid var(--accent)}
  .slide.dark .pain{background:rgba(255,255,255,.06)}

  .ph-fn{display:flex;flex-direction:column;gap:.8vh;align-items:flex-start}
  .ph-fn i,.ph-fn .lucide{width:1.7vw;height:1.7vw;stroke-width:1.4}
  .ph-fn span{font-family:var(--sans),var(--sans-zh);font-size:max(15px,.94vw);font-weight:500}

  .case-cell{display:flex;align-items:center;justify-content:center;text-align:center;
    background:var(--ink);padding:1.6vh 1vw;font-family:var(--sans),var(--sans-zh);
    font-size:max(14px,.92vw);font-weight:400;color:rgba(255,255,255,.82);line-height:1.3}
  .case-cell.case-more{color:var(--accent-bright);font-weight:500}

  /* 规格列表（幻真 Nano）*/
  .spec-list{display:grid;grid-template-columns:1fr 1fr;gap:1.2vh 2vw}
  .spec-item{display:flex;flex-direction:column;gap:.3vh;border-top:1px solid var(--border-subtle);padding-top:.9vh}
  .spec-item .k{font-family:var(--mono);font-size:max(13px,.78vw);letter-spacing:.1em;text-transform:uppercase;color:var(--text-helper)}
  .spec-item .v{font-family:var(--sans),var(--sans-zh);font-size:max(15px,.95vw);color:var(--text-primary);line-height:1.35}

  /* 信和案例 · 复制路径步骤 */
  .roll-step{flex:1;min-width:0;display:flex;flex-direction:column;gap:.5vh;padding:1.8vh 1vw;background:var(--grey-1);border-top:2px solid var(--grey-2)}
  .roll-step .rs-t{font-family:var(--sans),var(--sans-zh);font-weight:600;font-size:max(15px,1.1vw);line-height:1.15;color:var(--text-primary)}
  .roll-step .rs-d{font-family:var(--sans),var(--sans-zh);font-size:max(13px,.82vw);color:var(--text-helper)}
  .roll-step.roll-accent{background:var(--accent);border-top-color:var(--accent)}
  .roll-step.roll-accent .rs-t,.roll-step.roll-accent .rs-d{color:#fff}
  .roll-step.roll-accent .t-meta{color:rgba(255,255,255,.8)}
  .roll-step.roll-future{background:var(--paper);border:1px dashed var(--border-strong)}
  .roll-step.roll-future .rs-t{color:var(--accent)}
  .slide.dark .roll-step{background:rgba(255,255,255,.06)}

  /* 试点方案 · 步骤 */
  .trial-step{display:grid;grid-template-columns:auto 1fr;gap:1.4vw;align-items:start;padding:1.5vh 0;border-top:1px solid var(--border-subtle)}
  .trial-step .ts-n{font-family:var(--sans);font-weight:200;font-size:min(3.2vw,5.6vh);line-height:.9;color:var(--text-primary)}

  /* 9:16 竖版产品图占位（硬件页）*/
  .img-ph.r-9x16{aspect-ratio:9/16}

  /* 数据飞轮小格 */
  .fly{display:flex;flex-direction:column;gap:.3vh}

  /* 载体药丸标签（线上/线下载体）*/
  .pill{display:inline-flex;align-items:center;gap:.45em;border:1px solid var(--border-strong);padding:.5em .8em;font-family:var(--sans),var(--sans-zh);font-size:max(13px,.86vw);font-weight:500;color:var(--text-primary);line-height:1;white-space:nowrap}
  .pill i,.pill .lucide{width:1.1em;height:1.1em;stroke-width:1.6}
  .pill.accent{border-color:var(--accent);color:var(--accent)}
  .slide.dark .pill{border-color:rgba(255,255,255,.4);color:#fff}

  /* 封底联系方式行 */
  .ct-list{display:flex;flex-direction:column;gap:0}
  .ct-row{display:grid;grid-template-columns:auto 1fr;gap:1.4vw;align-items:center;padding:1.7vh 0;border-top:1px solid var(--border-subtle)}
  .ct-row:last-child{border-bottom:1px solid var(--border-subtle)}
  .ct-ico{width:max(42px,2.8vw);height:max(42px,2.8vw);display:flex;align-items:center;justify-content:center;background:rgba(0,47,167,.07);color:var(--accent);flex-shrink:0}
  .ct-ico i,.ct-ico .lucide{width:46%;height:46%;stroke-width:1.6}
  .ct-row .lbl{font-family:var(--mono);font-size:max(12px,.74vw);letter-spacing:.16em;text-transform:uppercase;color:var(--text-helper)}
  .ct-row .val{font-family:var(--sans),var(--sans-zh);font-weight:600;font-size:max(16px,1.05vw);color:var(--text-primary);margin-top:.3vh;letter-spacing:-.01em}
  .ct-row.accent .ct-ico{background:var(--accent);color:var(--accent-on)}
  .ct-row.accent .val{color:var(--accent)}

  /* 紧凑能力卡（8 格网格用）*/
  .cap-grid{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(2,1fr);gap:1.4vh 1.2vw;flex:1;min-height:0;margin-top:2.4vh}
  .cap-card{background:#f5f5f4;padding:1.7vh 1.1vw;display:flex;flex-direction:column;gap:.6vh;min-height:0;position:relative}
  .slide.dark .cap-card{background:rgba(255,255,255,.06)}
  .cap-card.accent{background:var(--accent);color:var(--accent-on)}
  .cap-card .cn{position:absolute;top:1.4vh;right:1vw;font-family:var(--mono);font-size:max(12px,.74vw);letter-spacing:.12em;color:var(--text-helper)}
  .cap-card.accent .cn{color:rgba(255,255,255,.7)}
  .cap-card .ci{width:2vw;height:2vw;stroke-width:1.4;color:var(--accent)}
  .cap-card.accent .ci{color:var(--accent-on)}
  .cap-card .ct{font-family:var(--sans),var(--sans-zh);font-weight:600;font-size:max(15px,1.08vw);color:var(--text-primary);line-height:1.2;letter-spacing:-.01em}
  .cap-card.accent .ct{color:var(--accent-on)}
  .cap-card .cd{font-family:var(--sans),var(--sans-zh);font-size:max(13px,.82vw);line-height:1.4;color:var(--text-secondary);margin-top:auto}
  .cap-card.accent .cd{color:rgba(255,255,255,.88)}
</style>"""

tpl = tpl.replace("</style>", EXTRA_CSS, 1)
tpl = tpl.replace("[必填] 替换为 PPT 标题 · Deck Title", "幻影未来 · 公司介绍 · AI 智能交互软硬件解决方案")

# 为每页注入 data-layout（按顺序映射到登记版式 Sxx）+ 自动页码
import re
LAYOUTS = ["SWISS-COVER-ASCII","S09","S03","S08","S19","S15","S18","S09","S04",
           "S04","S19","S16","S15","S17","S09","S19","S08","S04","S15","S08",
           "S15","S15","S11","S05","S13","S15","S09","S13","S15","S19","SWISS-CLOSING-ASCII"]

# 把旧的硬编码页码 "NN / 29" 统一替换为占位符，交给自动编号
slides = re.sub(r'\d{1,2} / 29', '{P} / {T}', slides)

sec_re = re.compile(r'<section class="slide[\s\S]*?</section>')
total = len(sec_re.findall(slides))
assert total == len(LAYOUTS), (total, len(LAYOUTS))

state = {"i": 0}
def _proc(m):
    block = m.group(0)
    i = state["i"]; state["i"] += 1
    lay = LAYOUTS[i]
    block = re.sub(r'^(<section\b[^>]*?)>',
                   lambda mm: mm.group(1) + f' data-layout="{lay}">', block, count=1)
    block = block.replace("{P}", f"{i+1:02d}").replace("{T}", str(total))
    return block
slides = sec_re.sub(_proc, slides)
assert state["i"] == len(LAYOUTS), state["i"]

i1 = tpl.index('<div id="deck">') + len('<div id="deck">')
i2 = tpl.index('<div id="nav">')
out = tpl[:i1] + "\n" + slides + "\n</div>\n\n" + tpl[i2:]

# ============ 锁定 16:9 舞台（信箱式 letterbox）============
# 把所有作为 CSS/JS 单位的 vw/vh（前面紧跟数字/./}/'/) ）转成容器查询单位 cqw/cqh，
# 使全部基于 vw/vh 的字号、间距、位移都相对“16:9 舞台”而非真实窗口缩放。
out = re.sub(r"(?<=[\d.}'\)])v([wh])(?![A-Za-z])", lambda m: "cq" + m.group(1), out)

# 用 #stage 包裹 hint + 背景canvas + deck + nav；stage 始终是窗口内最大的 16:9 盒子并居中
out = out.replace('<div id="hint">', '<div id="stage"><div id="hint">', 1)
out = out.replace('<div id="nav"></div>', '<div id="nav"></div>\n</div><!--/stage-->', 1)

STAGE_CSS = """<style id="stage-16x9">
  /* 整页锁定 16:9：窗口非 16:9 时上下/左右补黑边，内容比例恒定 */
  html,body{background:#000;overflow:hidden}
  #stage{
    position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);
    width:min(100vw, calc(100vh * 16 / 9));
    height:min(100vh, calc(100vw * 9 / 16));
    overflow:hidden;
    container-type:size;          /* 建立尺寸容器：内部 cqw/cqh 相对本舞台 */
    background:var(--paper);
  }
  /* deck/nav/hint 均改为相对舞台定位（container 已使 fixed 相对 #stage）*/
  #deck{inset:auto;left:0;top:0}
</style>
</head>"""
out = out.replace("</head>", STAGE_CSS, 1)

io.open(base+"index.html", "w", encoding="utf-8").write(out)
print("OK slides chars:", len(slides), " total:", len(out))
print("sections:", out.count('<section class="slide'))
