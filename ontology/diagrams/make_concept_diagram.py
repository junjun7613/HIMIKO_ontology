"""HIMIKO の概念図 (説明ページ用)。日本語版 jp.jpg と英語版 en.jpg を同じフォルダに出力する。"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Ellipse, Rectangle

T = {
 "jp": dict(font="Hiragino Sans", text="史料テキスト層", intr="史料内在知識層", extr="外在知識層", act="解釈行為",
   ann="アノテーション", ver="テキストの版", txt="テキスト", src="史料", stm="イベント言及", ref="エンティティ\n言及",
   eic="コンテキスト化\nエンティティ", ent="エンティティ", bears="保持", reading="読みの対象", target="対象範囲",
   body="紐付け", mentions="言及", references="参照"),
 "en": dict(font="Arial", text="Textual Layer", intr="Intrinsic Knowledge Layer", extr="Extrinsic Knowledge Layer",
   act="Interpretation Act", ann="Annotation", ver="Text Version", txt="Text", src="Source", stm="Statement",
   ref="Entity\nReference", eic="Entity\nInContext", ent="Entity", bears="bears", reading="isReadingOf",
   target="hasTarget", body="hasBody", mentions="mentions", references="references"),
}
W, H, INK = 2300, 1400, "#333333"
PT = 72 / 100  # 1 単位 = 1/100 インチ

def draw(lang):
    t = T[lang]
    plt.rcParams["font.family"] = [t["font"], "Hiragino Sans"]
    fig = plt.figure(figsize=(W / 100, H / 100))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")
    def band(x0, y0, x1, y1, c):
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec=c, lw=4.4, ls=(0, (4.2, 3.8)), zorder=1))
    def title(x, y, s, c, ha="left"):
        ax.text(x, y, s, color=c, fontsize=60 * PT, weight="bold", ha=ha, va="center")
    def box(x0, y0, w, s, h=126):
        ax.add_patch(Rectangle((x0, y0), w, h, fc="white", ec="#111111", lw=1.6, zorder=3))
        ax.text(x0 + w / 2, y0 + h / 2, s, fontsize=41 * PT, color="#111111", ha="center", va="center", linespacing=1.15, zorder=4)
    def line(pts, head=True, dash=False):
        lw = 3 if dash else 1.9
        xs, ys = zip(*pts)
        ax.plot(xs, ys, color=INK, lw=lw, ls=(0, (4, 3)) if dash else "-", zorder=2, solid_joinstyle="round")
        if head:
            ax.annotate("", xy=pts[-1], xytext=[(a * 2 + b * 8) / 10 for a, b in zip(pts[-2], pts[-1])],
                        arrowprops=dict(arrowstyle="-|>", color=INK, lw=lw, mutation_scale=22, shrinkA=0, shrinkB=0), zorder=5)
    def label(x, y, s):
        ax.text(x, y, s, fontsize=32 * PT, color=INK, ha="center", va="center", zorder=6,
                bbox=dict(fc="white", ec="none", pad=4))

    band(50, 730, 1035, 1270, "#649eef"); title(50, 672, t["text"], "#2e5fb3")
    band(1125, 730, 2100, 1270, "#ffa14f"); title(2100, 1332, t["intr"], "#ffa14f", "right")
    band(1565, 130, 2200, 815, "#2fca5b"); title(2230, 66, t["extr"], "#067a2b", "right")

    ax.add_patch(Ellipse((1025, 350), 860, 390, fill=False, ec="#111111", lw=3, ls=(0, (4, 3)), zorder=2))
    ax.text(1025, 350, t["act"], fontsize=60 * PT, color="#111111", ha="center", va="center")
    # 解釈行為による生成
    line([(1025, 545), (1025, 655)], head=False, dash=True)
    line([(1025, 655), (720, 655), (720, 773)], dash=True)
    line([(1025, 655), (1330, 655), (1330, 773)], dash=True)
    line([(1455, 350), (1640, 350), (1640, 615), (1720, 615)], dash=True)

    box(570, 773, 300, t["ann"]); box(570, 1079, 300, t["ver"]); box(90, 1079, 260, t["txt"]); box(90, 773, 260, t["src"])
    box(1174, 773, 312, t["stm"]); box(1720, 902, 312, t["ref"]); box(1720, 552, 312, t["eic"]); box(1720, 203, 312, t["ent"])

    line([(220, 899), (220, 1079)]); label(220, 983, t["bears"])
    line([(570, 1142), (350, 1142)]); label(465, 1142, t["reading"])
    line([(720, 899), (720, 1079)]); label(720, 983, t["target"])
    # アノテーション → 言及
    line([(870, 836), (1174, 836)]); label(952, 836, t["body"])
    ax.plot([1080, 1080, 1236], [836, 1000, 1000], color=INK, lw=1.9, zorder=2)
    ax.add_patch(Arc((1250, 1000), 28, 28, theta1=180, theta2=360, color=INK, lw=1.9, zorder=2))
    line([(1264, 1000), (1720, 1000)])
    # 版 → 言及
    line([(870, 1142), (1876, 1142), (1876, 1028)]); label(1560, 1142, t["mentions"])
    line([(1250, 1142), (1250, 899)]); label(1250, 1072, t["mentions"])
    line([(1486, 836), (1610, 836), (1610, 935), (1720, 935)]); label(1610, 885, t["references"])
    line([(1876, 902), (1876, 678)]); line([(1876, 552), (1876, 329)])
    line([(2032, 965), (2145, 965), (2145, 266), (2032, 266)])
    fig.savefig(Path(__file__).parent / f"{lang}.jpg", dpi=200, facecolor="white", pil_kwargs={"quality": 92})

for lang in T:
    draw(lang)
