"""Analysis helpers: confounding check and effect tables."""
import pandas as pd
from scipy import stats


def pooled_vs_within_section(df, x_vars, y_vars, section_col="section"):
    """Spearman correlation pooled across all students vs within each section.

    Within-section: rank both variables, subtract each section's mean rank,
    then correlate. If a pooled link vanishes here, section was confounding it.
    """
    rows = []
    for y in y_vars:
        for x in x_vars:
            pooled, _ = stats.spearmanr(df[x], df[y])
            ranks = df[[x, y]].rank()
            ranks = ranks - ranks.groupby(df[section_col]).transform("mean")
            rows.append({"outcome": y, "habit": x, "pooled": pooled,
                         "within_section": ranks.corr().iloc[0, 1]})
    return pd.DataFrame(rows)


def effects_table(model):
    """Estimate, 95% CI and p-value for the standardized (`_z`) predictors only."""
    ci = model.conf_int()
    keep = [name for name in model.params.index if name.endswith("_z")]
    return pd.DataFrame({"effect": model.params[keep], "ci_low": ci.loc[keep, 0],
                         "ci_high": ci.loc[keep, 1], "p_value": model.pvalues[keep]}).round(2)
