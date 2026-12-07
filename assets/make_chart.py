import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
data = [  # opponent, W, D, L  (duplicate pairs, V3.4's view, standard blinds)
 ("caller", 10, 0, 0), ("trapper", 8, 2, 0), ("overfolder", 6, 4, 0), ("rangebot", 9, 32, 9),
 ("bluffer_low", 8, 54, 18), ("bluffer_mid", 9, 48, 23), ("adaptive", 10, 46, 24),
 ("bluffer_high", 7, 56, 27), ("pressure", 10, 45, 35)]
themes = {"light": dict(bg="#ffffff", txt="#191919", sub="#666666", w="#257de0", d="#efefef", l="#ec4647", lab_on={"w":"#ffffff","d":"#191919","l":"#ffffff"}),
          "dark":  dict(bg="#191919", txt="#efefef", sub="#9c9c9c", w="#338ced", d="#383838", l="#eb6263", lab_on={"w":"#ffffff","d":"#efefef","l":"#191919"})}
for name, t in themes.items():
    fig, ax = plt.subplots(figsize=(8.6, 4.6), dpi=100)
    fig.patch.set_facecolor(t["bg"]); ax.set_facecolor(t["bg"])
    for i, (opp, w, d, l) in enumerate(reversed(data)):
        n = w + d + l; left = 0
        for key, v in (("w", w), ("d", d), ("l", l)):
            frac = v / n
            if frac > 0:
                ax.barh(i, frac, left=left, height=0.62, color=t[key], edgecolor=t["bg"], linewidth=2)
                if frac >= 0.06:
                    ax.text(left + frac / 2, i, str(v), ha="center", va="center", fontsize=9, color=t["lab_on"][key])
            left += frac
        ax.text(1.01, i, "n=%d" % n, va="center", fontsize=9, color=t["sub"])
    ax.set_yticks(range(len(data))); ax.set_yticklabels([o for o, *_ in reversed(data)], color=t["txt"], fontsize=10)
    ax.set_xlim(0, 1); ax.set_xticks([0, .25, .5, .75, 1]); ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"], color=t["sub"], fontsize=9)
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0)
    fig.text(0.015, 0.955, "UO-Monte V3.4 vs the practice opponents: duplicate-pair results", color=t["txt"], fontsize=12.5, weight="bold")
    fig.text(0.015, 0.905, "Share of seat-swapped pairs won, drawn and lost (labels are pair counts). Standard blinds, seeds 601–640, 761–810.",
             color=t["sub"], fontsize=8.5)
    handles = [plt.Rectangle((0,0),1,1,color=t[k]) for k in ("w","d","l")]
    leg = ax.legend(handles, ["V3.4 won pair", "Draw", "V3.4 lost pair"], loc="lower center", bbox_to_anchor=(0.5, -0.2), ncol=3, frameon=False, fontsize=9)
    for tx in leg.get_texts(): tx.set_color(t["txt"])
    fig.tight_layout(rect=(0, 0, 0.97, 0.88))
    fig.savefig("results-%s.svg" % name, facecolor=t["bg"]); fig.savefig("results-%s.png" % name, facecolor=t["bg"])
    plt.close(fig)
print("ok")
