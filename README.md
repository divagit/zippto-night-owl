# Zippto Night Owl — Unit Economics, Operations & Experiment Analysis

An end-to-end data cleaning, exploratory analysis, and business evaluation project analyzing Zippto's **Night Owl** late-night delivery launch (**00:00–03:59 IST**), launched on **28 September 2026** across **Bengaluru, Mumbai, Gurugram, and Hyderabad**.

---

## Executive Summary

Since launch (**56 nights: 28 Sep – 22 Nov 2026**), Night Owl has captured strong demand and customer loyalty, but **unit economics are negative across every city** under the current cost structure:

* **16.89%** of post-launch delivered orders occur at night (**29,343 / 173,726**).
* **85.72%** night repeat rate (**7,687 / 8,968** customers placed 2+ night orders).
* **80.31%** on-time delivery at night (vs. **66.58%** day).
* **-₹21.52** contribution margin per night order (including the ₹2,300/store/night fixed cost across 16 night-enabled stores = **₹2,060,800** total), compared to **+₹97.17** per day order.
* **2.72%** night refund rate — **1.5× higher** than day (**1.81%**), parent-attributed via `-R` suffix stripping.
* **+14.85% lift** in night orders per assigned user from the free-delivery experiment (**0.7467** vs. **0.6501**), though lift decayed to **-0.03% by Week 47**.

---

## Business Questions & Answers (Q1–Q12)

All metrics are computed on **cleaned data** (duplicates removed, test orders excluded, 13 city spelling variants standardized to 4 cities, and `legacy_pos` UTC timestamps converted to IST).

| Q# | Business Question | Answer |
| :--- | :--- | :--- |
| **Q1** | Delivered orders after cleaning (all 16 weeks) | **316,981** |
| **Q2** | Net GMV (GMV minus refunds) by city since launch, ranked | 1. **Bengaluru:** ₹32,123,771.74<br>2. **Mumbai:** ₹29,164,027.49<br>3. **Gurugram:** ₹17,017,372.66<br>4. **Hyderabad:** ₹16,815,852.52 |
| **Q3** | Share of orders since launch that are night orders (%) | **16.89%** (29,343 / 173,726) |
| **Q4** | Average order value (GMV) since launch | **Night:** ₹475.08 \| **Day:** ₹575.30 |
| **Q5** | On-time % (delivered within promised minutes) since launch | **Night:** 80.31% \| **Day:** 66.58% |
| **Q6** | Contribution margin per order since launch (incl. night store cost) | **Night:** **-₹21.52** \| **Day:** **+₹97.17** |
| **Q7** | City with the most negative contribution margin per night order | **Hyderabad:** **-₹52.14** *(Gurugram: -₹50.65, Mumbai: -₹9.41, Bengaluru: -₹1.77)* |
| **Q8** | Night repeat rate (≥2 night orders since launch) | **85.72%** (7,687 / 8,968 customers) |
| **Q9** | Refund rate (refunded GMV as % of GMV) since launch | **Night:** **2.72%** \| **Day:** **1.81%** |
| **Q10** | Duplicate order rows removed | **3,702** duplicate `order_id` rows *(1,133 exact full-row duplicates)* |
| **Q11** | Raw rows with timestamps stamped in UTC | **102,224** |
| **Q12** | Free-delivery experiment: night orders per assigned user & % lift | **Control:** 0.6501 (13,589 / 20,902)<br>**Free Delivery:** 0.7467 (15,754 / 21,098)<br>**Lift:** **+14.85%** |

---

## Free-Delivery Experiment Readout (Night Window)

* **Randomisation:** Valid — SRM check `p = 0.3389` (`21,098` free delivery vs. `20,902` control); city balance `p = 0.4925`.
* **Order-level AOV:** Flat (`₹474.54` control vs. `₹475.54` treatment, `p = 0.7072`).
* **Conversion Rate:** No significant lift (`21.18%` vs. `21.53%`, `+1.67%`, `p = 0.3773`).
* **Night Orders / User:** `+14.85%` overall (`0.6501` → `0.7467`, 95% CI `[+0.0670, +0.1262]`, `p = 1.66e-10`).
* **Night Margin / User (pre-store cost):** **`-30.96%`** (`₹40.30` → `₹27.82`, 95% CI `[-₹14.16, -₹10.80]`, `p = 5.50e-48`).
* **Novelty Effect:** Lift fell steadily from **`+36.57%` in Week 40** to **`+7.47%` in Week 46** and **`-0.03%` in Week 47**. **Recommendation:** Discontinue free night delivery.

---

## Repository Structure

```text
zippto-night-owl/
├── notebooks/
│   ├── 01_cleaning.ipynb      # Deduplication, UTC→IST conversion, city standardization, unit economics & EDA
│   └── 02_analysis.ipynb      # Q1–Q12 calculations, M2/M4 analysis & Matplotlib/Seaborn visualizations
├── Data/
│   └── raw/                   # Metadata & instructions (large CSVs ignored via .gitignore)
├── cfo_memo.md                # 1-page executive recommendation memo
├── README.md                  # Project overview & Q1–Q12 answer table
├── requirements.txt           # Python dependencies
└── .gitignore                 # Excludes large raw/cleaned CSVs and local temp files
```
---

## Key Data Quality Fixes Handled

1. **Deduplication:** Removed **3,702** duplicate `order_id` rows (`1,133` exact full-row duplicates), bringing raw orders from **340,249** to **336,547** unique records.
2. **Test orders:** Removed **900** unique test orders (`917` raw test rows: `870` delivered, `30` canceled).
3. **Timezone alignment:** Converted **100,886** clean `legacy_pos` orders (**102,224** raw rows) from **UTC** to **Asia/Kolkata (IST)**, fixing night/day window attribution around midnight.
4. **City standardization:** Mapped **13 variant city spellings** (`BLR`, `Bangalore`, `Bombay`, `Gurgaon`, `Hyd`, etc.) to **4 canonical cities** (`Bengaluru`, `Mumbai`, `Gurugram`, `Hyderabad`) with **0 unmatched stores**.
5. **Refund attribution:** Stripped the **`-R`** suffix from **10,005** unique refund rows (**10,128** raw rows) and joined them back to their original delivered parent orders (**0 unmatched rows**).
6. **Cancellations & nulls:** Excluded **8,661** non-test canceled rows; verified **0 missing `delivered_minutes`** on clean delivered orders and **0 unmatched join keys** across `customers`, `experiment_assignment`, `stores`, and `riders`.
7. **Fixed store cost:** Spread **₹2,300/store/night** across all **16 night-enabled stores × 56 nights = ₹2,060,800** (including zero-order store-nights).

**Final reconciliation:** `336,547` unique records − `900` test orders − `8,661` cancellations − `10,005` refund rows = **`316,981` clean delivered orders**.

---

## How to Run Locally

1. Clone the repository and place the raw dataset files inside `Data/raw/`.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
3. Run `notebooks/01_cleaning.ipynb` end-to-end to generate `Data/cleaned/`.
4. Run `notebooks/02_analysis.ipynb` to reproduce all **Q1–Q12** outputs and charts.

## Tech Stack

* **Python** (`pandas`, `numpy`, `matplotlib`, `seaborn`,`scipy`)
* **Jupyter Notebook / VS Code**