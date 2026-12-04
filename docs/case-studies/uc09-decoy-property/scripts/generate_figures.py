"""Render UC09 figures from previously reported aggregates, not raw records."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parents[1] / "figures"
OUT.mkdir(exist_ok=True)
plt.rcParams["svg.fonttype"] = "path"


def bars(name, title, labels, series, xlabel):
    fig, ax = plt.subplots(figsize=(9, max(3, len(labels)*0.65+1.5)))
    y = np.arange(len(labels))
    width = 0.7 / len(series)
    for j, (label, values) in enumerate(series):
        rects = ax.barh(y + (j-(len(series)-1)/2)*width, values,
                        height=width, label=label)
        ax.bar_label(rects, fmt="%.3g", padding=3, fontsize=8)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlabel(xlabel)
    ax.set_title(title)
    ax.axvline(0, color="gray", linewidth=0.7)
    ax.margins(x=0.15)
    ax.legend()
    fig.tight_layout()
    fig.savefig(OUT / name)
    plt.close(fig)


def heat(name, title, labels, matrix):
    fig, ax = plt.subplots(figsize=(7, 6))
    im = ax.imshow(matrix, vmin=0, vmax=1, cmap="Blues")
    ax.set_xticks(range(len(labels)), labels, rotation=30, ha="right")
    ax.set_yticks(range(len(labels)), labels)
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            ax.text(j, i, f"{value:.2f}", ha="center", va="center",
                    color="white" if value > 0.65 else "black")
    fig.colorbar(im, ax=ax, label="Jaccard coefficient")
    ax.set_title(title)
    fig.tight_layout()
    fig.savefig(OUT / name)
    plt.close(fig)


def main():
    bars("01-price-distribution.svg", "Price bands by split",
         ["0–100k","100–200k","200–300k","300–400k","400–500k",
          "500–600k","600–700k","700–800k","800–1000k"],
         [("Train (345)", np.array([16,40,79,77,43,35,17,13,25])/345*100),
          ("Test (114)", np.array([6,14,20,31,12,15,3,5,8])/114*100)],
         "Share within split (%)")
    bars("02-station-price.svg", "Median price by station travel time",
         ["<=23 min","23–30 min","30–60 min",">60 min"],
         [("Train", [62,35,27,20]),("Test",[67,35.5,29.5,18.5])],
         "Median price per tsubo (10,000 original units)")
    labels = ["Station time","Land area","Frontage","Road width","Coverage ratio","Floor area ratio"]
    bars("03-price-correlation.svg","Spearman correlation with price",labels,
         [("Train",[-.713,-.247,-.093,.26,.533,.513]),
          ("Test",[-.707,-.278,-.277,.328,.524,.505])],"Spearman rho")
    bars("04-model-error.svg","OOF errors (345 rows, 5 folds)",
         ["Median","Ridge","Spline Ridge","Random Forest","Extra Trees"],
         [("MAE",[16.4443,11.1151,9.7474,9.9662,10.1605]),
          ("RMSE",[22.0427,14.4752,12.747,12.9994,13.1677])],
         "Error (10,000 original price units)")
    bars("05-residual-threshold.svg","Downward price deviation",
         [">100k",">150k",">200k"],
         [("Train OOF",np.array([63,36,20])/345*100),
          ("Test",np.array([21,14,6])/114*100)],"Share within split (%)")
    heat("06-score-agreement.svg","Score agreement: top 12",
         ["Absolute","Relative","Log","Scaled","Lower limit"],
         [[1,.5,.5,1,.85],[.5,1,1,.5,.41],[.5,1,1,.5,.41],
          [1,.5,.5,1,.85],[.85,.41,.41,.85,1]])
    heat("07-model-agreement.svg","Model agreement: top 12",
         ["Ridge","Spline Ridge","RF","Extra Trees"],
         [[1,.5,.41,.5],[.5,1,.5,.5],[.41,.5,1,.6],[.5,.5,.6,1]])
    bars("08-candidate-profile.svg","Group medians (other group = 100)",
         labels+["Price per tsubo"],
         [("Candidates (12)",100*np.array([27.5,125,10,4.25,60,200,235000])/
           np.array([30,157.5,12,5,40,80,350000])),
          ("Others (102)",np.full(7,100))],"Ratio of group medians (%)")
    bars("09-fold-error.svg","Spline Ridge: validation fold MAE",
         ["Fold 1","Fold 2","Fold 3","Fold 4","Fold 5"],
         [("MAE",np.array([112063,98403,90474,100844,85586])/10000)],
         "MAE (10,000 original price units)")
    bars("10-lower-limit.svg","Test observations relative to lower limit",
         ["Below limit","At or above limit"],
         [("Test (114)",[12/114*100,102/114*100])],"Share (%)")


if __name__ == "__main__":
    main()
