"""HIMIKO: テキスト層から解釈層までのつながりのモデル概念図 (テキスト層 2.2.0 / 内在知識層 0.5.0)。

出力: himiko_layer_chain.png (同じフォルダ)
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

plt.rcParams["font.family"] = ["Hiragino Sans"]
INK, GREY = "#222222", "#666666"
LAYER = {  # (背景, 枠)
    "phys": ("#eef4fb", "#4a7ab8"),
    "intr": ("#eef8ef", "#3f8f4f"),
    "extr": ("#fbf3e8", "#b9802f"),
    "intp": ("#f4eefa", "#7a55a8"),
}
EXT = "#8a8a8a"  # 既存語彙 (oa:, prov:, hico:) の矢印

fig, ax = plt.subplots(figsize=(18.5, 11.2))
ax.set_xlim(0, 16.1)
ax.set_ylim(-0.25, 10.75)
ax.axis("off")


def band(x0, x1, y0, y1, key, title, sub):
    bg, fg = LAYER[key]
    ax.add_patch(FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0,rounding_size=0.12",
                                fc=bg, ec=fg, lw=1.2, zorder=0))
    ax.text(x0 + 0.15, y1 - 0.2, title, ha="left", va="top", fontsize=12.5, weight="bold", color=fg)
    ax.text(x0 + 0.15, y1 - 0.55, sub, ha="left", va="top", fontsize=8.4, color=GREY)


def box(x, y, w, h, title, key, sub=None, attrs=(), dashed=False, tsize=10.2):
    fg = LAYER[key][1]
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc="white", ec=fg, lw=1.6, ls="--" if dashed else "-", zorder=3))
    ty = y + h / 2 - 0.2
    ax.text(x, ty, title, ha="center", va="center", fontsize=tsize, weight="bold", color=INK, zorder=4)
    if sub:
        ax.text(x, ty - 0.24, sub, ha="center", va="center", fontsize=7.8, color=GREY, zorder=4)
    for i, a in enumerate(attrs):
        ax.text(x, ty - 0.24 * (2 if sub else 1) - 0.22 * i, a, ha="center", va="center",
                fontsize=7.9, color=INK, family=["Menlo", "Hiragino Sans"], zorder=4)
    return dict(x=x, y=y, w=w, h=h)


def edge(p, q, label="", color=INK, rad=0.0, lx=None, ly=None, ha="center", ls="-", size=8.4, lw=1.3):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=13, lw=lw, color=color, ls=ls,
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=2, shrinkB=2, zorder=2))
    if label:
        mx = (p[0] + q[0]) / 2 if lx is None else lx
        my = (p[1] + q[1]) / 2 if ly is None else ly
        ax.text(mx, my, label, ha=ha, va="center", fontsize=size, color=color, zorder=5,
                family=["Menlo", "Hiragino Sans"],
                bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))


def L(b):  return (b["x"] - b["w"] / 2, b["y"])
def R(b):  return (b["x"] + b["w"] / 2, b["y"])
def T(b):  return (b["x"], b["y"] + b["h"] / 2)
def B(b):  return (b["x"], b["y"] - b["h"] / 2)


ax.text(0.1, 10.6, "HIMIKO：史料のテキストから解釈行為までのつながり", fontsize=15, weight="bold",
        color=INK, va="center")
ax.text(0.1, 10.22, "史料テキスト層 2.2.0（旧称：史料物理層。接頭辞 hmkp: は不変）／ 内在知識層 0.5.0 ／ 解釈層 0.4.0。太字の黒矢印は HIMIKO の語彙、灰色の矢印は既存の語彙"
        "（W3C Web Annotation の oa:、PROV-O の prov:、HiCO の hico:）。\n破線の箱は記述があるときだけ作るリソース。",
        fontsize=8.8, color=GREY, va="center")

# ---- 層の帯 ----
band(0.05, 7.75, 2.95, 9.95, "phys", "史料テキスト層 hmkp:", "テキストを担う媒体と、版つきテキスト上のスタンドオフ・アノテーション")
band(7.9, 11.45, 2.95, 9.95, "intr", "史料内在知識層 hmki:", "史料の中で言及されること")
band(11.6, 16.05, 2.95, 9.95, "extr", "史料外在知識層 hmke:", "史料を越えた実体と、その文脈")
band(0.05, 16.05, -0.2, 2.75, "intp", "解釈層 hmkia:", "誰が・いつ・何に基づいて作ったか")

# ---- 物理層 ----
src = box(1.15, 8.2, 1.95, 0.75, "hmkp:Source", "phys", "石材・パピルスなど")
txt = box(4.05, 8.2, 2.3, 0.75, "hmkp:Text", "phys", "碑文 1 件（URI は不変）")
ver = box(4.05, 6.5, 2.3, 1.05, "hmkp:TextVersion", "phys", ".../text:EDCS-…/v/<hash>", ["hmkp:textContent"])
chr_ = box(1.15, 6.5, 1.95, 1.05, "hmkp:Character", "phys", "<版>/char/<位置>", ["hmkp:offset, hmkp:char"],
           dashed=True)
img = box(1.15, 4.75, 1.95, 0.8, "oa:Annotation", "phys", "文字と画像の対応", ["motivatedBy oa:linking"], dashed=True)
reg = box(1.15, 3.5, 1.95, 0.72, "IIIF 画像の領域", "phys", "oa:FragmentSelector, xywh", dashed=True,
          tsize=9.4)
tgt = box(4.05, 4.75, 2.0, 0.8, "oa:SpecificResource", "phys", "<annotation>/target", tsize=9.6)
pos = box(3.3, 3.5, 2.05, 0.72, "oa:TextPositionSelector", "phys", None, ["oa:start, oa:end"], tsize=8.6)
quo = box(5.5, 3.5, 2.05, 0.72, "oa:TextQuoteSelector", "phys", None, ["oa:exact"], tsize=8.6)
ann = box(6.75, 4.75, 1.8, 1.0, "oa:Annotation", "phys", "版の本文の範囲への注釈",
          ["motivatedBy", "describing / identifying"], tsize=9.6)

edge(R(src), L(txt), "hmkp:bears", INK, ly=8.37)
edge(T(ver), B(txt), "prov:specializationOf", EXT, lx=4.05, ly=7.4)
ax.add_patch(FancyArrowPatch((5.2, 6.73), (5.2, 6.27), arrowstyle="-|>", mutation_scale=12, lw=1.2, color=EXT,
                             connectionstyle="arc3,rad=-1.6", zorder=2))
ax.text(5.78, 6.5, "prov:wasRevisionOf\n（前の版）", fontsize=7.8, color=EXT, ha="left", va="center",
        family=["Menlo", "Hiragino Sans"])
edge(R(chr_), L(ver), "dcterms:\nisPartOf", EXT, ly=6.5, size=7.6)
edge(T(img), B(chr_), "oa:hasTarget", EXT, lx=1.15, ly=5.57, size=7.6)
edge(B(img), T(reg), "oa:hasTarget", EXT, lx=1.15, ly=4.08, size=7.6)
edge(L(ann), R(tgt), "", EXT)
ax.text(5.45, 5.02, "oa:\nhasTarget", fontsize=7.4, color=EXT, ha="center", va="center",
        family=["Menlo", "Hiragino Sans"])
edge(T(tgt), B(ver), "oa:hasSource", EXT, lx=4.05, ly=5.57)
edge((3.6, 4.35), T(pos), "", EXT)
edge((4.5, 4.35), T(quo), "", EXT)
ax.text(4.4, 4.08, "oa:hasSelector", fontsize=7.8, color=EXT, ha="center", va="center",
        family=["Menlo", "Hiragino Sans"], bbox=dict(fc="white", ec="none", pad=0.4))
# Text → Annotation (右側を回る)
ax.plot([5.2, 7.35, 7.35], [8.2, 8.2, 5.6], color=INK, lw=1.0, zorder=2)
edge((7.35, 5.6), (7.35, 5.15), "", INK, lw=1.0)
ax.text(6.28, 8.36, "hmkp:hasAnnotation", fontsize=7.8, color=INK, ha="center", va="center",
        family=["Menlo", "Hiragino Sans"])

# ---- 内在知識層 ----
stm = box(9.68, 6.5, 3.05, 1.05, "hmki:Statement", "intr", "イベント言及（出来事・状態・関係）",
          ["hmki:statementType"])
ref = box(9.68, 4.75, 3.05, 1.05, "hmki:EntityReference", "intr", "人物・場所などへの一回的な言及",
          ["hmki:surfaceForm, hmki:hasRole"])
edge(B(stm), T(ref), "hmki:references", INK, lx=9.68, ly=5.62)
edge(R(ann), L(ref), "oa:hasBody", EXT, ly=4.9, size=7.8)
edge((7.0, 5.15), L(stm), "oa:hasBody", EXT, lx=7.95, ly=6.05, size=7.8)
# Text → Statement / EntityReference
ax.plot([4.05, 4.05, 9.68], [8.58, 9.02, 9.02], color=INK, lw=1.3, zorder=2)
edge((9.68, 9.02), T(stm), "", INK)
ax.text(6.85, 9.02, "hmkp:mentions（→ Statement / EntityReference）", fontsize=8.4, color=INK, ha="center",
        va="center", family=["Menlo", "Hiragino Sans"], bbox=dict(fc=LAYER["phys"][0], ec="none", pad=0.6))

# ---- 外在知識層 ----
ent = box(14.0, 6.5, 3.0, 0.95, "hmke:Entity", "extr", "史料を越えた実体（人物・都市など）")
eic = box(14.0, 4.75, 3.0, 1.15, "hmke:EntityInContext", "extr", "時間・場所・役割の文脈におかれた実体",
          ["hmke:hasTimeSpan, hasLocation,", "eventSince / eventUntil …"])
edge(R(ref), L(eic), "", INK)
ax.text(11.86, 4.28, "hmki:\nreferences-\nEntityInContext", fontsize=7.6, color=INK, ha="center", va="center",
        family=["Menlo", "Hiragino Sans"])
edge((11.2, 5.15), L(ent), "", INK)
ax.text(11.85, 6.0, "hmki:\nreferencesEntity", fontsize=7.6, color=INK, ha="center", va="center",
        family=["Menlo", "Hiragino Sans"], bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.9))
edge(T(eic), B(ent), "hmke:contextualAspectOf", INK, lx=14.0, ly=5.65)

# ---- 解釈層 ----
act = box(8.3, 1.15, 3.95, 1.6, "hmkia:InterpretationAct", "intp", "hico:InterpretationAct, prov:Activity の下位クラス",
          ["CreationAct（作成）／ UpdateAct（更新）", "prov:startedAtTime, epig:activityType",
           "prov:used（依拠した資料・版）"])
agt = box(3.25, 1.15, 3.0, 1.05, "prov:Agent", "intp", "LLM・ソフトウェア・研究者",
          ["prov:SoftwareAgent / prov:Person"])
crit = box(13.65, 1.15, 3.2, 1.05, "hico:InterpretationCriterion", "intp", "解釈の基準（照合規則・プロンプトなど）",
           ["rdfs:comment"], tsize=9.8)
edge(L(act), R(agt), "", EXT)
ax.text(5.53, 1.45, "prov:\nwasAssociatedWith", fontsize=7.8, color=EXT, ha="center", va="center",
        family=["Menlo", "Hiragino Sans"])
edge(R(act), L(crit), "", EXT)
ax.text(11.15, 1.45, "hico:hasInterpretation-\nCriterion", fontsize=7.8, color=EXT, ha="center", va="center",
        family=["Menlo", "Hiragino Sans"])
ax.text(0.25, 0.05, "行為どうし：hmkia:revises（先行する行為を改める）、cito:agreesWith / cito:disagreesWith（支持・批判、削除）\n"
        "URI を変えないリソースの以前の値・範囲は prov:Entity として残し、prov:wasInvalidatedBy で更新・削除の行為を示す",
        fontsize=8.1, color=GREY, va="center", ha="left")

# 生成の関係（各層 → 解釈行為）
bus_y = 2.5
for b in (ann, ref, eic):
    ax.plot([b["x"], b["x"]], [b["y"] - b["h"] / 2, bus_y], color=EXT, lw=1.2, ls="--", zorder=1)
ax.plot([ann["x"], eic["x"]], [bus_y, bus_y], color=EXT, lw=1.2, ls="--", zorder=1)
edge((8.3, bus_y), T(act), "", EXT, lw=1.2)
ax.text(12.4, 2.17, "prov:wasGeneratedBy（作成した行為、一つ）／ prov:wasInfluencedBy（以後に改めた行為）\n"
        "TextVersion・Statement も同じく",
        fontsize=8.0, color=EXT, ha="center", va="center", family=["Menlo", "Hiragino Sans"])

out = Path(__file__).with_name("himiko_layer_chain.png")
fig.savefig(out, dpi=200, bbox_inches="tight", facecolor="white")
print(out)
