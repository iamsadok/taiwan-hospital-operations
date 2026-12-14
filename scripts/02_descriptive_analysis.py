# 02. 描述性統計與資料視覺化
import pandas as pd
import matplotlib.pyplot as plt
import os

plt.rcParams["font.sans-serif"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False

os.makedirs("output/figures", exist_ok=True)
os.makedirs("output/tables", exist_ok=True)
df=pd.read_csv(
    "data/raw/hospital_alos_114.csv",
    encoding="cp950"
)
df_county=df[
    df["縣市別"]!="合計"
].copy()
#1.篩選特定病床類別
general_bed=df_county.loc[
    df_county["病床別"]=="醫院一般病床合計"
]
print(general_bed[["縣市別","ALOS"]])
general_bed_sorted=general_bed.sort_values(
    by="ALOS",
    ascending=False
)
print(general_bed_sorted[["縣市別","ALOS"]])

#2.描述性統計
print("醫院一般病床合計-描述性統計")
print(general_bed["ALOS"].describe())
print("中位數",general_bed["ALOS"].median())
alos_range=(
    general_bed["ALOS"].max()-general_bed["ALOS"].min()
)
print("最大最小值差距",alos_range)

#3.繪製各縣平均住院日數長條圖
plt.figure(figsize=(12,6)) #設定圖表大小
plt.bar(
    general_bed_sorted["縣市別"],
    general_bed_sorted["ALOS"]
)
plt.title("各縣市醫院一般病床平均住院日數")
plt.xlabel("縣市")
plt.ylabel("平均住院日數(天)")
plt.xticks(rotation=45) #旋轉縣市名稱
plt.tight_layout() #調整版面
#輸出圖表
plt.savefig(
    "output/figures/general_bed_alos.png",
    dpi=300,
    bbox_inches="tight"
) 
plt.show()

#輸出描述性統計結果
descriptive_stats=general_bed["ALOS"].describe()
descriptive_stats.to_csv(
    "output/tables/general_bed_descriptive_stats.csv",
    encoding="utf-8-sig"
)
#4.各縣市平均住院日數排名
ranking=general_bed.sort_values(
    by="ALOS",
    ascending=False
).copy()
ranking=ranking.reset_index(drop=True)
ranking.insert(
    0,
    "排名",
    range(1,len(ranking)+1)
)
print("各縣市醫院一般病床平均住院日排名")
print(ranking[["排名","縣市別","ALOS"]])
ranking.to_csv(
    "output/tables/general_bed_ranking.csv",
    index=False,
    encoding="utf-8-sig"
)

# 5. 比較不同病床類別的平均住院日數
bed_comparison=df_county[
    df_county["病床別"].isin([
        "醫院一般病床合計",
        "急性一般病床"
    ])
].copy() #選取兩種病床別

comparison_table=bed_comparison.pivot(
    index="縣市別",
    columns="病床別",
    values="ALOS"
) #將資料轉換成比較表格
print("不同病床類別平均住院日比較")
print(comparison_table)

comparison_table["住院日差異"]=(
    comparison_table["醫院一般病床合計"]
    -comparison_table["急性一般病床"]
)#計算兩種類別差異
print("兩種病床類別住院日數差異")
print(comparison_table)

#6.繪製不同病床類別的比較長條圖
comparison_sorted=comparison_table.sort_values(
    by="醫院一般病床合計",
    ascending=False
)
comparison_sorted[
    ["醫院一般病床合計","急性一般病床"]
].plot(
 kind="bar",
 figsize=(14,6)   
)
plt.title("各縣市不同病床類別平均住院日數比較")
plt.xlabel("縣市")
plt.ylabel("平均住院日數(天)")
plt.xticks(rotation=45)
plt.legend(title="病床類別")
plt.tight_layout()
plt.savefig(
    "output/figures/bed_category_comparison.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

#7. 各病床類別描述性統計
bed_summary=(
    df_county.groupby("病床別")["ALOS"]
    .describe()
)
print("各病床類別描述性統計")
print(bed_summary)
bed_summary.to_csv(
    "output/tables/bed_category_descriptive_stats.csv",
    encoding="utf-8-sig"
)

#8. 各病床類別平均住院日數排名
bed_ranking=(
    df_county.groupby("病床別")["ALOS"]
    .mean()
    .reset_index()
)
bed_ranking=bed_ranking.sort_values(
    by="ALOS",
    ascending=False
)
bed_ranking=bed_ranking.reset_index(drop=True)
bed_ranking.insert(
    0,
    "排名",
    range(1,len(bed_ranking)+1)
)
print("各病床類別平均住院日數排名")
print(bed_ranking)
bed_ranking.to_csv(
    "output/tables/bed_category_ranking.csv",
    index=False,
    encoding="utf-8-sig"
)

#8.各病床類別平均住院日數長條圖
bed_ranking_sorted=bed_ranking.sort_values(
    by="ALOS",
    ascending=False
)
plt.figure(figsize=(14,8))
plt.barh(
    bed_ranking_sorted["病床別"],
    bed_ranking_sorted["ALOS"]
)
plt.gca().invert_yaxis()
plt.title("各病床類別平均住院日數比較")
plt.xlabel("平均住院日數(天)")
plt.ylabel("病床類別")
plt.tight_layout()

plt.savefig(
    "output/figures/bed_category_ranking.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

#9.不同病床類別平均住院日數箱形圖
selected_beds=[
    "急性一般病床",
    "慢性一般病床",
    "精神急性一般病床",
    "精神慢性一般病床",
    "慢性呼吸照護病床"
]
boxplot_data=df_county[
    df_county["病床別"].isin(selected_beds)
]

boxplot_data.boxplot(
    column="ALOS",
    by="病床別",
    grid=False,
    figsize=(12,6)
)
plt.title("不同病床別平均住院日數")
plt.suptitle("")
plt.xlabel("病床類別")
plt.ylabel("平均住院日數(天)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(
    "output/figures/bed_category_boxplot.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()