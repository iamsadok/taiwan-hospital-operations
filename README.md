# Taiwan Hospital Operations Analysis
# 114年台灣醫院病床平均住院日數分析

## 一、專案簡介（Project Overview）

本專案使用 Python 分析台灣各縣市不同病床類別的平均住院日數（Average Length of Stay, ALOS），透過資料整理、描述性統計、資料視覺化及相關性分析，觀察不同病床類別的住院日數分布與縣市差異。

本專案主要練習 Python 在醫療管理資料分析及公共衛生研究中的應用。

## 二、使用工具（Tools）

- Python
- Pandas：資料整理與統計分析
- NumPy：數值運算
- Matplotlib：資料視覺化
- VS Code：程式開發環境

## 三、資料來源與說明（Data Source）

**資料集名稱：** 醫院平均住院日數統計

**資料提供機關：** 衛生福利部統計處

**資料來源：** [政府資料開放平臺－醫院平均住院日數統計](https://data.gov.tw/dataset/173207)

**使用資料年度：** 民國114年

**資料格式：** CSV

**主要欄位：**

| 欄位 | 說明 |
|---|---|
| 縣市別 | 台灣各縣市 |
| 病床別 | 不同醫療病床類別 |
| ALOS | 平均住院日數 |

原始資料共 621 筆，排除「合計」資料後，共 594 筆縣市層級資料。

**資料授權：** 政府資料開放授權條款－第1版。

## 四、分析內容（Analysis）

### 1. 資料檢查與整理

- 檢查資料筆數與欄位。
- 檢查缺失值及重複資料。
- 檢查 ALOS 等於 0 的資料。
- 排除「合計」資料，建立縣市層級分析資料。

### 2. 描述性統計與資料視覺化

- 計算各病床類別平均住院日數。
- 分析醫院一般病床平均住院日數的縣市差異。
- 建立縣市排名。
- 比較醫院一般病床合計與急性一般病床。
- 使用長條圖及箱形圖呈現分析結果。

### 3. 相關性分析

- 計算不同病床類別之間的 Pearson 相關係數。
- 使用相關性熱圖呈現分析結果。
- 使用散佈圖觀察精神急性一般病床與精神慢性一般病床的相關性。
- 加入線性趨勢線輔助觀察。

## 五、主要分析發現（Key Findings）

- 醫院一般病床合計的縣市平均住院日數，呈現一定程度的地區差異。
- 花蓮縣的醫院一般病床平均住院日數，在本次縣市比較中最高。
- 精神急性一般病床與精神慢性一般病床的 Pearson 相關係數約為 0.535，呈現正相關。
- 不同病床類別的平均住院日數分布具有明顯差異。

## 六、專案限制（Limitations）

- 本專案使用縣市層級資料，無法直接推論個別病患的住院情形。
- 縣市平均值為未加權平均，不能直接視為全國加權平均住院日數。
- ALOS 為 0 的資料保留於分析中，其統計意義仍需依據原始資料定義確認。
- Pearson 相關分析僅呈現變數間的線性關聯，不能推論因果關係。
- 各病床類別可能存在合計與細分類別重疊的情況，解讀時須留意。

## 七、專案執行方式（How to Run）

### 1. 安裝套件

```bash
pip install -r requirements.txt
```

### 2. 執行分析程式

請在專案根目錄依序執行：

```bash
python scripts/01_data_inspection.py
python scripts/02_descriptive_analysis.py
python scripts/03_correlation_analysis.py
```

分析結果將輸出至：

- `output/figures/`
- `output/tables/`

## 八、專案資料夾結構（Project Structure）

```text
taiwan-hospital-operations/
├── data/
│   └── raw/
│       └── hospital_alos_114.csv
├── scripts/
│   ├── 01_data_inspection.py
│   ├── 02_descriptive_analysis.py
│   └── 03_correlation_analysis.py
├── output/
│   ├── figures/
│   └── tables/
├── README.md
└── requirements.txt
```
