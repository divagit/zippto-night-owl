# Memo: Zippto Night Owl — Performance Review & Profitability Plan

**To:** Chief Financial Officer  
**From:** Data Analytics Team  
**Date:** December 26, 2026  
**Subject:** Night Owl Post-Launch Review (28 Sep – 22 Nov 2026) — Strong Demand, Negative Unit Economics

---

## 1. Bottom Line

Night Owl has **strong product-market fit** (**16.89%** of all post-launch delivered orders, **85.72%** repeat rate, and **80.31%** on-time delivery), but it is **losing money in every city**. Across the first 56 nights, each night order generates **-₹21.52** in contribution margin versus **+₹97.17** during the day.

**Recommendation:** **Do not shut down Night Owl.** Instead, **restructure store hours and footprint in Hyderabad and Gurugram**, **sunset blanket free night delivery / adjust pricing and basket minimums**, and **fix the elevated night refund rate** to bring the program to break-even.

---

## 2. The Numbers at a Glance

| Metric | Night (00:00–03:59 IST) | Day (04:00–23:59 IST) | Key Takeaway |
| :--- | :---: | :---: | :--- |
| **Delivered Orders** | 29,343 (16.89%) | 144,383 (83.11%) | Healthy night demand |
| **Average Order Value (GMV)** | ₹475.08 | ₹575.30 | **₹100.22 lower** at night |
| **Rider Cost / Order** | ₹58.00 | ₹34.00–₹42.00 | Peak labor cost during night hours |
| **On-Time Delivery %** | 80.31% | 66.58% | Operations are faster at night |
| **Refund Rate (% of GMV)** | **2.72%** | 1.81% | **1.5× higher** leakage at night (parent-attributed) |
| **Contribution Margin / Order** | **-₹21.52** | **+₹97.17** | Includes ₹2,060,800 fixed night store cost |

### Night Performance by City (4 Night-Enabled Stores per City; ₹515,200 Fixed Cost Each)

| City | Night Orders | Contribution Before Store Cost | Net Contribution (After Store Cost) | CM / Night Order |
| :--- | :---: | :---: | :---: | :---: |
| **Bengaluru** | 10,070 | ₹497,384 | -₹17,816 | **-₹1.77** |
| **Mumbai** | 8,973 | ₹430,778 | -₹84,422 | **-₹9.41** |
| **Gurugram** | 5,239 | ₹249,820 | -₹265,380 | **-₹50.65** |
| **Hyderabad** | 5,061 | ₹251,304 | -₹263,896 | **-₹52.14** |

---

## 3. Free-Delivery Experiment Findings

* **Control:** 0.6501 night orders per assigned user (`13,589 / 20,902`)
* **Free Delivery:** 0.7467 night orders per assigned user (`15,754 / 21,098`)
* **Headline Lift:** **+14.85%** (`+0.0966` orders/user, 95% CI `[+0.0670, +0.1262]`, `p = 1.66e-10`)
* **Randomisation Check:** Valid — SRM `p = 0.3389` (`21,098` free delivery vs. `20,902` control); city balance `p = 0.4925`.
* **Conversion & AOV:** No significant lift in conversion (`21.18%` vs. `21.53%`, `p = 0.3773`) or order-level AOV (`₹474.54` vs. `₹475.54`, `p = 0.7072`).
* **Margin Impact (pre-store cost):** **-30.96%** night margin per assigned user (`₹40.30` → `₹27.82`, `diff = -₹12.48`, 95% CI `[-₹14.16, -₹10.80]`, `p = 5.50e-48`).
* **Novelty Effect:** Weekly lift decayed steadily from **+36.57% (Week 40)** to **+7.47% (Week 46)** and **-0.03% (Week 47)**.

While free delivery successfully drove short-term order frequency, the lift vanished by Week 47 while permanently cutting variable margin per user by ~31%. **Blanket free night delivery should be sunset immediately.**

---

## 4. Recommended Actions (Next 30 Days)

1. **Right-size Hyderabad & Gurugram immediately:** Both cities generate roughly half the night volume of Bengaluru/Mumbai while carrying the same **₹515,200** fixed store cost. Consolidate from 4 night-enabled stores to **2 high-demand hub stores per city** (or cut the lowest-volume 02:00–04:00 hours) to recover **~₹515,000** per 56-night cycle.
2. **Raise minimum order value / tier delivery fees:** With night rider cost at **₹58** and night AOV at **₹475**, discontinue blanket free delivery and introduce a **₹499 minimum basket for free delivery** (and a small-basket fee below ₹300).
3. **Cut the night refund rate (2.72% → <1.8%):** Audit the top root causes of night refunds (missing items, wrong items, stockouts) at the 16 night-enabled stores.
4. **Scale Bengaluru & Mumbai once break-even:** At **-₹1.77** and **-₹9.41** per order, both cities are **one small lever away from profitability**. Modest AOV or refund improvements will flip them positive.