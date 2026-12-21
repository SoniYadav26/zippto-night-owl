# Zippto Night Owl — Analysis Report

## 1. CFO Memo (1 Page) 
**Decision:** **Do not keep blanket free-delivery night operations across all 4 cities.** Keep midnight-to-4 AM delivery only in **Bengaluru** (and selectively **Mumbai**) with delivery-fee recovery or minimum-order thresholds; **pause/re-scope Hyderabad and Gurugram** until night density improves.

**3 Pieces of Evidence:**
1. **Negative Unit Economics:** Night orders average **−₹20.99** contribution margin vs **+₹97.19** for day orders, driven by ₹58.00 rider cost and ₹69.70 allocated night-store cost (including zero-order store-nights).
2. **City Disparity:** Losses are concentrated in **Hyderabad (−₹51.38)** and **Gurugram (−₹49.70)**, whereas **Bengaluru (−₹1.40)** is nearly break-even.
3. **Free Delivery Burns Cash Without Fixing Margin:** While `free_delivery` significantly increases night order frequency (`+0.0966` orders/user, 95% CI `[0.0670, 0.1262]`, `p = 1.66e-10`), weekly night contribution margin remains deeply negative (e.g., Week 6: `−₹32.22` vs `−₹7.94` in control).

**Key Risks:**
* **Rider & store-night fixed-cost drag** during low-volume hours.
* **Refund & promo leakage** eroding net revenue.
* **Experiment/walkthrough risks:** check whether day-order cannibalization or novelty decay shifts long-term ROI.

---

## 2. Data Quality Summary (M1)
* Exact duplicate rows removed (`orders.csv`)
* City aliases normalized to canonical names (`Bengaluru`, `Mumbai`, `Hyderabad`, `Gurugram`, including `Gurgaon`)
* Mixed UTC/IST timestamps converted to `Asia/Kolkata` before applying the 00:00–04:00 IST night window
* Test orders (`is_test == True`) excluded; negative/refund rows isolated from delivered order counts
* Full before/after table saved in `outputs/m1_audit.csv`

---

## 3. Answers to the 12 Questions (M3)
Exported in `outputs/m3_answers_table.csv` (paste/format as a Markdown table alongside the exact SQL/Pandas queries before final submission).

---

## 4. Experiment Readout (M4)
* **Randomisation:** Balanced across `free_delivery` (21,098) and `control` (20,902).
* **Frequency Effect:** Welch t-test confirms significant lift (`+0.0966`, 95% CI `[0.0670, 0.1262]`, `p = 1.66e-10`).
* **Novelty & Margin:** Tracked in `outputs/m4_weekly_experiment.csv`; free delivery raises volume but worsens night margin.

---

## 5. AI Judgment (M7)
* **Where AI helped:** Structuring notebook cells, regex checks for mixed UTC/IST timestamps, and drafting the memo outline.
* **How I verified:** Inspected raw CSV values directly, checked `nulls` and `Min/Max IST`, and manually audited outputs after each cell.
* **Where AI was wrong:** The initial city mapping missed **`Gurgaon`**, leaving 9,219 rows unmapped until caught by `value_counts()` and merged into `Gurugram`.