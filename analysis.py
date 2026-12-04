"""Portfolio reconstruction of the completed automobile visualization lab."""
import argparse
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("csv",type=Path)
    args=parser.parse_args()
    df=pd.read_csv(args.csv)
    means=df.groupby("Recession").Automobile_Sales.mean()
    print("Rows:",len(df),"Year range:",df.Year.min(),df.Year.max())
    print("Mean sales by recession flag:",means.to_dict())
    out=Path(__file__).resolve().parent;out.mkdir(exist_ok=True)
    fig,ax=plt.subplots(figsize=(8,4.8),layout="constrained")
    ax.bar(["Non-recession","Recession"],[means[0],means[1]],color=["#006b63","#b86718"])
    ax.bar_label(ax.containers[0],fmt="%.1f",padding=3)
    ax.set_ylim(0,max(means)*1.18);ax.set_ylabel("Mean automobile sales (course data units)")
    ax.set_title("Sales by recession status | IBM reference dataset")
    fig.savefig(out/"recession_sales.png",dpi=150);plt.close(fig)
    fig,ax=plt.subplots(figsize=(9,4.8),layout="constrained")
    df.groupby("Year").Automobile_Sales.mean().plot(ax=ax,color="#006b63")
    ax.set(title="Annual mean automobile sales | 1980–2023 reference data",xlabel="Year",ylabel="Mean sales (course data units)")
    ax.grid(axis="y",alpha=.25)
    fig.savefig(out/"annual_sales.png",dpi=150);plt.close(fig)

if __name__=="__main__":
    main()
