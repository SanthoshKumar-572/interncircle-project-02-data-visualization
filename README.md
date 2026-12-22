# InternCircle Project 02 — Data Visualization with Matplotlib & Seaborn

**Author:** Santhosh Kumar R
**Internship:** InternCircle Data Science & AI

## Live Links
- **Live dashboard:** https://santhoshkumar-572.github.io/interncircle-project-02-data-visualization/
- **Notebook (Colab):** https://colab.research.google.com/github/SanthoshKumar-572/interncircle-project-02-data-visualization/blob/main/Project_02_Data_Visualization_Matplotlib_Seaborn.ipynb
- **Notebook (GitHub):** https://github.com/SanthoshKumar-572/interncircle-project-02-data-visualization/blob/main/Project_02_Data_Visualization_Matplotlib_Seaborn.ipynb

## Objective
Create informative charts — histograms, heatmaps, box plots and correlation matrices — from a real dataset, with custom color palettes and clear plot formatting, and tell a story through visual graphics.

## Dataset
Seaborn built-in **Tips** dataset (`sns.load_dataset('tips')`): 244 restaurant bills with `total_bill`, `tip`, `sex`, `smoker`, `day`, `time` and party `size`. Bonus charts use the Flights, Iris and Penguins datasets (CSVs bundled in `data/`).

## Charts Created (8+ chart types, one-sentence takeaway under each)
| # | Chart | Library | Takeaway |
|---|-------|---------|----------|
| 1 | Histogram + KDE of `total_bill` (bins=20) | Seaborn | Most bills are $10–$25; right-skewed |
| 2 | Scatter `total_bill` vs `tip`, colored by day | Seaborn | Tips rise with bill, correlation 0.68 |
| 3 | Box plot of tip by day | Seaborn | Weekend tips are higher |
| 4 | Bar chart of average tip by day (groupby) | Matplotlib | Sunday = highest average tip |
| 5 | Bar chart of average bill by day | Matplotlib | Sunday $21.41 vs Friday $17.15 |
| 6 | Correlation heatmap (numeric columns) | Seaborn | Bill–tip link is strongest (0.68) |
| 7 | Violin plot bill by time & sex | Seaborn | Dinner bills higher than lunch |
| 8 | Donut chart of tip share by day | Matplotlib | Saturday = largest tip share |
| 9 | Count plot + KDE plot | Seaborn | Sat dinner busiest; tip % ~15% both times |
| 10 | 4-panel subplot dashboard | Matplotlib | One-view summary of the story |
| + | Bonus: line, heatmap, pair plot, KDE, count, box+strip | Both | Flights / Iris / Penguins insights |

Every chart has a title, labeled axes, legends where needed, readable fonts and one consistent color palette.

## Key Insights
- Average bill **$19.79**, average tip **$3.00**, average tip rate **16.1%**.
- Bill–tip correlation **0.68** — bigger bills earn bigger tips.
- Weekends win: Sunday highest average bill/tip; Saturday largest total tip share.
- Tip percentage is stable at lunch and dinner; party size raises total tip ($1.43 → $5.22).
- Smoker status makes little difference to the bill.

## Project Structure
```
├── Project_02_Data_Visualization_Matplotlib_Seaborn.ipynb   # executed notebook (main submission)
├── visualization.py        # script that regenerates all 16 charts
├── index.html              # live dashboard (GitHub Pages)
├── charts/                 # 16 chart PNGs
├── data/                   # tips, flights, iris, penguins CSVs
├── requirements.txt
└── README.md
```

## How to Run
```bash
pip install pandas matplotlib seaborn jupyter
python visualization.py        # saves all charts to charts/
jupyter notebook Project_02_Data_Visualization_Matplotlib_Seaborn.ipynb
```
Or open the Colab link above and run all cells.

## Tools
Python · Pandas · NumPy · Matplotlib · Seaborn
