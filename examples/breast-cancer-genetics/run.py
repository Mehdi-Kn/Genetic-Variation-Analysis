"""Compare discovery and replication using published odds ratios and intervals."""

from charts import (
    DATA,
    figure,
    finish,
    read,
    save,
    verify,
    INK,
    TEAL,
    RUST,
    BLUE,
    GRAY,
    np,
    pd,
)
from scipy.stats import norm

verify()
frame = read(DATA / "stages.tsv")
assert len(frame) == 12 and not frame.duplicated(["marker", "stage"]).any()
assert ((frame.lower < frame.OR) & (frame.OR < frame.upper)).all()
rows = []
for marker, group in frame.groupby("marker", sort=False):
    assert group.alleles.nunique() == 1
    g = group.set_index("stage")
    s = g.loc[["I", "II"]]
    assert (
        s[["cases", "controls"]].sum() == g.loc["I & II", ["cases", "controls"]]
    ).all()
    b = np.log(s.OR)
    se = np.log(s.upper / s.lower) / (2 * norm.ppf(0.975))
    w = 1 / se**2
    pooled = (w * b).sum() / w.sum()
    margin = norm.ppf(0.975) / np.sqrt(w.sum())
    diff = b.iloc[1] - b.iloc[0]
    rows.append(
        [
            marker,
            s.OR.iloc[0],
            s.OR.iloc[1],
            np.exp(diff),
            np.exp(pooled),
            np.exp(pooled - margin),
            np.exp(pooled + margin),
            g.loc["I & II", "OR"],
            int(s.lower.iloc[1] > 1),
        ]
    )
out = pd.DataFrame(
    rows,
    columns=[
        "marker",
        "OR_I",
        "OR_II",
        "ratio_II_to_I",
        "approx_OR",
        "lower",
        "upper",
        "published_combined_OR",
        "stage_II_CI_above_one",
    ],
)
assert out.stage_II_CI_above_one.sum() == 2
save(out, "replication")
src = "Long et al. (2010), Table 2   /   four selected breast cancer markers   •   per-allele odds ratios"
fig = figure(
    "Do the breast cancer associations persist in stage II?",
    "Points and 95% intervals are published adjusted estimates. A vertical line marks equal odds.",
    10.5,
    6.2,
)
ax = fig.add_axes([0.23, 0.18, 0.59, 0.59])
ax.axvline(1, color=GRAY, ls="--")
for j, (stage, c) in enumerate([("I", BLUE), ("II", RUST)]):
    d = frame[frame.stage == stage]
    y = np.arange(4) + (j - 0.5) * 0.32
    ax.errorbar(
        d.OR,
        y,
        xerr=[d.OR - d.lower, d.upper - d.OR],
        fmt="o",
        color=c,
        lw=2,
        capsize=3,
        label="Stage " + stage,
    )
    for z, r in zip(y, d.itertuples()):
        ax.text(
            1.04,
            z,
            f"{r.OR:.2f}  ({r.lower:.2f}–{r.upper:.2f})",
            transform=ax.get_yaxis_transform(),
            va="center",
            fontsize=9,
        )
ax.set_yticks(range(4), [f"{r.marker}  {r.alleles}" for r in d.itertuples()])
ax.set(
    xscale="log",
    xlim=(0.94, 1.49),
    ylim=(3.6, -0.6),
    xlabel="Odds ratio per reported risk allele  ·  logarithmic axis",
)
ax.set_xticks([1, 1.1, 1.2, 1.3, 1.4], ["1.0", "1.1", "1.2", "1.3", "1.4"])
ax.minorticks_off()
ax.legend(ncol=2, frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.02))
finish(fig, "forest", src)
fig = figure(
    "How closely does a summary reconstruction agree?",
    "Approximate fixed-effect pooling uses rounded intervals. The combined paper estimate is a comparison only.",
    10.6,
    5.6,
)
ax = fig.add_axes([0.20, 0.20, 0.72, 0.56])
for i, r in enumerate(out.itertuples()):
    ax.plot([r.approx_OR, r.published_combined_OR], [i, i], lw=2, color=GRAY)
ax.scatter(out.approx_OR, range(4), color=TEAL, s=85, label="Reconstructed")
ax.scatter(
    out.published_combined_OR,
    range(4),
    marker="|",
    color=RUST,
    s=250,
    label="Published",
    linewidth=3,
)
ax.set_yticks(range(4), out.marker)
ax.set(xlabel="Combined per-allele odds ratio, stages I and II", ylim=(3.5, -0.5))
ax.legend(ncol=2, frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1))
finish(fig, "pooled", src)
print(out.to_string(index=False))
