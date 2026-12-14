# 03. 不同病床類別相關性分析
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# 設定中文字型
plt.rcParams["font.sans-serif"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False

# 建立輸出資料夾
os.makedirs("output/figures", exist_ok=True)
os.makedirs("output/tables", exist_ok=True)

# 匯入資料
df = pd.read_csv(
    "data/raw/hospital_alos_114.csv",
    encoding="cp950"
)

# 排除全國合計資料
df_county = df[
    df["縣市別"] != "合計"
].copy()

#1.選取五種病床類別
selected_beds=[
    "急性一般病床",
    "慢性一般病床",
    "精神急性一般病床",
    "精神慢性一般病床",
    "慢性呼吸照護病床"
]
correlation_data=df_county[
    df_county["病床別"].isin(selected_beds)
]
correlation_table=correlation_data.pivot(
    index="縣市別",
    columns="病床別",
    values="ALOS"
)
print("不同病床類別平均住院日數資料")
print(correlation_table)

#2.計算Pearson相關係數
correlation_matrix=correlation_table.corr(
    method="pearson"
)
print("不同病床類別相關係數")
print(correlation_matrix)

correlation_matrix.to_csv(
    "output/tables/bed_category_correlation.csv",
    encoding="utf-8-sig"
)
#3.繪製相關係數熱圖
plt.figure(figsize=(10,8))
plt.imshow(
    correlation_matrix,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)
plt.colorbar(label="Pearson相關係數")
plt.xticks(
    range(len(correlation_matrix.columns)),
    correlation_matrix.columns,
    rotation=30
)
plt.yticks(
    range(len(correlation_matrix.index)),
    correlation_matrix.index
)
plt.title("不同病床類別平均住院日數相關性")
plt.tight_layout()
plt.savefig(
    "output/figures/bed_category_correlation.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

#4.精神急性與精神慢性一般病床散佈圖
scatter_data=correlation_table[[
    "精神急性一般病床",
    "精神慢性一般病床"
]
].dropna()
#設定x、y軸
x=scatter_data["精神急性一般病床"]
y=scatter_data["精神慢性一般病床"]
#計算線性趨勢
slope, intercept=np.polyfit(x,y,1)
#計算趨勢線x、y軸
x_line=np.linspace(x.min(),x.max(),100)
y_line=slope*x_line+intercept
#計算Pearson相關係數
r=x.corr(y)
#繪製散佈圖
plt.scatter(
    x,
    y,
    alpha=0.8
)
#繪製趨勢線
plt.plot(
    x_line,
    y_line,
    linestyle="--",
    label="線性趨勢線"
)
plt.title(f"精神急性與精神慢性一般病床相關性(r={r:.3f})")
plt.xlabel("精神急性一般病床平均住院日數(天)")
plt.ylabel("精神慢性一般病床平均住院日數(天)")
plt.legend()
plt.tight_layout()

plt.savefig(
    "output/figures/mental_bed_scatter.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()