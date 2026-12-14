import pandas as pd
df=pd.read_csv(
    "data/raw/hospital_alos_114.csv",
    encoding="cp950"
)
#1.查看資料
print(df.head())
print(df.shape)
df.info()
print(df.describe())

#檢查資料品質
print("缺失值數量")
print(df.isnull().sum())

print("重複資料數量")
print(df.duplicated().sum())

print("ALOS等於0的數量")
print((df["ALOS"]==0).sum())

#2.找出病床類別ALOS等於0資料
zero_summary=(
    df[df["ALOS"]==0]
    .groupby("病床別")
    .size()
    .reset_index(name="零值筆數")
)
zero_summary=zero_summary.sort_values(
    by="零值筆數",
    ascending=False
)
print(zero_summary)

#3.計算各病床別零值比例
total_count=df.groupby("病床別").size() #各病床別資料筆數
zero_count=df[df["ALOS"]==0].groupby("病床別").size().reindex(total_count.index, fill_value=0) #各病床類別零直筆數
quality_summary=pd.DataFrame({
    "總筆數":total_count,
    "零值筆數":zero_count
}) #整合統計結果
quality_summary["非零筆數"]=(
    quality_summary["總筆數"]-quality_summary["零值筆數"]
) #計算非零筆數
quality_summary["零值比例"]=(
    quality_summary["零值筆數"]/quality_summary["總筆數"]*100
) #計算零值比例
quality_summary=quality_summary.sort_values(
    by="零值比例",
    ascending=False
)
print(quality_summary)

#4.建立縣市層級分析資料
df_county=df[df["縣市別"]!="合計"].copy() #排除合計資料
print("原始資料筆數：",len(df))
print("排除合計後筆數：",len(df_county))
print(df_county.groupby("病床別").size())