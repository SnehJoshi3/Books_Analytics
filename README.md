# Books Catalog — Inventory & Pricing Analytics

An end-to-end data analytics project transforming raw book catalog data (`500` titles across `7` genres) into an actionable **Power BI Inventory & Pricing Health Dashboard** using **Python (`pandas`)** for feature engineering and **DAX** for dynamic KPIs.

> **Dashboard Preview**
> <img width="1198" height="677" alt="Screenshot 2026-12-10 144354" src="https://github.com/user-attachments/assets/f7c29d39-11fd-4c47-b340-7c3147e76efe" />


---

## 🎯 Business Problem
Raw catalog tables (`Price`, `Stock`, `Published_Year`) don't directly tell an inventory manager where capital is tied up or which books need urgent restocking. This project answers three core questions:
1. **Capital Allocation:** Which genres and broad categories (`Fiction` vs. `Non-Fiction`) hold the most inventory value?
2. **Restock & Overstock Risk:** Which titles are **Out of Stock** (`Stock = 0`), **Low Stock** (`Stock 1–15`), or **Overstocked** (`Stock > 75`) across different price points?
3. **Era & Pricing Trends:** How does average inventory value per title shift across publishing eras (`Classic` through `Recent`)?

---

## 📊 Dataset Overview (`Books.csv`)
* **Rows:** `500` unique book titles (`0` missing values)
* **Raw Columns:** `Book_ID`, `Title`, `Author`, `Genre`, `Published_Year` (`1900–2023`), `Price` (`$5.07–$49.98`), `Stock` (`0–100`)
* **Genres (`7`):** Science Fiction, Fantasy, Non-Fiction, Mystery, Romance, Biography, Fiction

---

## ⚙️ Feature Engineering (`Python / pandas`)
Instead of relying on raw columns alone, the following domain-driven features were engineered:

| Feature | Logic / Formula | Analytical Purpose |
| :--- | :--- | :--- |
| `Inventory_Value` | `Price * Stock` | Measures total capital tied up per title (`$684.64K` catalog total) |
| `Stock_Tier` | `Out of Stock` (`0`), `Low` (`1–15`), `Healthy` (`16–75`), `Overstock` (`> 75`) | Segments inventory risk for scatter plot & filtering |
| `Publishing_Era` | `Classic` (`<1950`), `Mid-Century` (`1950–89`), `Modern` (`1990–2014`), `Recent` (`2015+`) | Chronological era analysis instead of arbitrary decades |
| `Broad_Category` | `Fiction` vs. `Non-Fiction` | High-level category comparison across the `7` genres |
| `Price_vs_Genre_Avg` | `Price - mean(Price by Genre)` | Identifies overpriced/underpriced titles relative to genre peers |
| `Title_Word_Count` | Word count of `Title` | Explores title length patterns |
| `Author_Book_Count` | Count of titles per `Author` | Flags repeat authors in the catalog |

---

## 📈 Key Insights from the Dashboard
* **Total Inventory Value:** **$684.64K** across 500 titles, with an average catalog price of **$27.37**.
* **Top Genres by Value:** `Science Fiction` (**$113K**), `Fantasy` (**$104K**), and `Non-Fiction` (**$104K**) lead total inventory value, while `Fiction` holds the lowest (**$82K**).
* **Immediate Stock Risks:** **5 titles** are completely out of stock (`Stock = 0`), and **57 high-value books** (`Price >= $45`) sit across varying stock tiers requiring targeted restock monitoring.
* **Publishing Era Trend:** `Recent` titles (`2015+`) carry the highest average inventory value per title (**$1,605**), compared to `Classic` (**$1,303**), `Mid-Century` (**$1,397**), and `Modern` (**$1,374**).
---

## 🛠️ Tech Stack
* **Data Cleaning & Feature Engineering:** Python (`pandas`, `numpy`)
* **Visualization & Modeling:** Power BI Desktop, DAX (`CALCULATE`, `SWITCH`, `PERCENTILEX.INC`)

Credits to respective people for dataset.
