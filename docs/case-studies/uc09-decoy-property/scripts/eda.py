"""Reproduce existing EDA from private CSVs. Only aggregate figures are saved."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler, SplineTransformer

Y = "price_per_tsubo"
X = ["minute_to_station", "land_space", "frontage_length",
     "frontal_road_width", "building_land_ratio", "floor_land_ratio"]
CATS = ["land_shape", "frontal_road_direction", "frontal_road_kind"]
LABELS = ["Station time", "Land area", "Frontage", "Road width",
          "Coverage ratio", "Floor area ratio"]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--train", required=True)
    parser.add_argument("--test", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    tr, te = [pd.read_csv(f) for f in (args.train, args.test)]
    for d in (tr, te):
        if d[X+[Y]].isna().any().any() or not (d[Y]>0).all():
            raise ValueError("Missing numeric values or nonpositive price")
    def save(fig, name):
        fig.tight_layout()
        fig.savefig(args.out / name)
        plt.close(fig)
    fig, ax = plt.subplots()
    ax.boxplot([tr[Y]/1e4, te[Y]/1e4], labels=["Train","Test"],
               showfliers=False, whis=0)
    ax.set_ylabel("Price per tsubo (10,000 original units)")
    ax.set_title("Quartile boxes only")
    save(fig, "11-price-quartiles.svg")
    corr = tr[X].corr(method="spearman")
    fig, ax = plt.subplots(figsize=(8,6))
    im = ax.imshow(corr, vmin=-1, vmax=1, cmap="coolwarm")
    ax.set_xticks(range(6), LABELS, rotation=45, ha="right")
    ax.set_yticks(range(6), LABELS)
    for i in range(6):
        for j in range(6):
            ax.text(j,i,f"{corr.iloc[i,j]:.2f}",ha="center",va="center")
    fig.colorbar(im, ax=ax, label="Spearman rho")
    save(fig, "12-feature-correlation.svg")
    for c in CATS:
        groups = [d.groupby(c)[Y].agg(["size","median"]) for d in (tr,te)]
        keep = groups[0].index[groups[0]["size"]>=10].intersection(
            groups[1].index[groups[1]["size"]>=10])
        if len(keep):
            fig, ax = plt.subplots(figsize=(9,4))
            x = np.arange(len(keep))
            for j,g in enumerate(groups):
                ax.bar(x+(j-.5)*.35,g.loc[keep,"median"]/1e4,.35,
                       label=["Train","Test"][j])
            ax.set_xticks(x, [str(v) for v in keep], rotation=25, ha="right")
            ax.set_xlabel(c)
            ax.set_ylabel("Median price per tsubo (10,000 original units)")
            ax.legend()
            save(fig, f"13-{c}.svg")
    cv = KFold(5, shuffle=True, random_state=42)
    scores = []
    for name, nonlinear in [("Linear",[]),("Station spline",[X[0]]),
                            ("All numeric spline",X)]:
        linear = [c for c in X if c not in nonlinear]
        transformers = [("category",OneHotEncoder(handle_unknown="ignore"),CATS)]
        if linear:
            transformers.append(("linear",StandardScaler(),linear))
        if nonlinear:
            transformers.append(("spline",make_pipeline(
                SplineTransformer(n_knots=4,degree=2),StandardScaler()),nonlinear))
        model = make_pipeline(ColumnTransformer(transformers,sparse_threshold=0),
                              Ridge(alpha=10))
        scores.append(-cross_val_score(model,tr[X+CATS],tr[Y],cv=cv,
                      scoring="neg_mean_absolute_error").mean())
    fig, ax = plt.subplots()
    ax.bar(["Linear","Station spline","All numeric spline"],np.array(scores)/1e4)
    ax.set_ylabel("5-fold CV MAE (10,000 original units)")
    save(fig,"14-multivariate-cv.svg")

if __name__ == "__main__":
    main()
