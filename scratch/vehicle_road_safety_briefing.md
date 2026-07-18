# Operational Briefing: Vehicle-Specific Road Safety Analytics (1993–2025)
**Prepared for**: Tamil Nadu State Transport Authority (TNSTA)  
**Prepared by**: Lead Data Scientist & Safety Analyst  
**Document Reference**: TNSTA-VRSA-2026-07-18  

---

## 1. Executive Summary
This briefing presents a comprehensive, time-series-oriented assessment of traffic safety in Tamil Nadu spanning 32 years (1993–2025). The state has experienced an increase in road motorization, which has driven an upward trajectory in crash frequencies. Over this period, total accidents increased from **34,925 (1993)** to **70,916 (2025(P))** (+103%), while fatalities rose from **7,349** to **18,274** (+148.7%). 

The analysis reveals a rising lethality index (fatality-to-crash ratio), demonstrating that crashes have become more severe over time. By incorporating vehicle-type distributions and district-level risk normalization, this document establishes the structural drivers of severity and outlines actionable, data-backed policy recommendations.

---

## 2. Pattern & Time-Series Inflection Analysis

### A. Phase 1: High-Volume Scale-Up (1993–2010)
* **Trend**: Total accidents increased from 34,925 (1993) to 64,996 (2010) (+86.1%). Concurrently, fatalities rose from 7,349 to 15,409 (+109.7%).
* **Analysis**: Rapid economic expansion and highway construction outpaced speed enforcement and vehicle crashworthiness during this period.

### B. Phase 2: Reporting Standardization (2016–2017)
* **Trend**: Between 2016 and 2017, total accidents fell from **71,431** to **66,763** (-6.5%), but Grievous Accidents rose by **346%** (from 6,262 to 27,927), and Minor Accidents fell by **58.6%** (from 46,908 to 19,404).
* **Analysis**: This inflection represents a policy-driven standardization of crash severity reporting. Strictly classifying injuries improved data reliability but introduced a statistical discontinuity in the historical time series.

### C. Phase 3: Pandemic Lockdown & Post-Pandemic Rebound (2020–2025)
* **2020 Lockdown Shock**: Total accidents fell to **49,844** (-20.5% vs 2019) and fatalities fell to **14,527** (-19.9%).
* **2024(P)–2025(P) Rebound**: Rebounding mobility drove accidents up to **70,916** and fatalities to **18,274** by 2025(P), indicating that safety metrics reverted as soon as normal transit resumed.

### D. Severity lethality Curve (1993–2025)
By calculating the Lethality Index (Fatalities per 100 Accidents), we track crash severity over the timeline:
* **1993**: 21.0%
* **2000**: 19.0%
* **2010**: 23.7%
* **2020**: 29.2% (Peak severity due to empty roads promoting speeding during lockdowns)
* **2023**: 27.3%
* **2025(P)**: 25.8%

---

## 3. Vehicle-Type Risk Distribution Profile

Using vehicle-type share data, we isolate the safety profiles of different transport modes in the state:

```mermaid
pie title Tamil Nadu Accident Shares by Vehicle Type
    "Two-Wheelers" : 44.49
    "Four-Wheelers" : 27.56
    "Goods Carriages" : 15.00
    "Others" : 12.95
```

* **Two-Wheelers**: Contribute to **44.49% of total accidents** and represent the largest share of fatalities (**42.46%**). Two-wheelers remain the most vulnerable road users due to lack of structural protection.
* **Four-Wheelers (Cars/Jeeps/LMVs)**: Account for **27.56% of accidents** and **22.12% of fatalities**.
* **Goods Carriages (Trucks/Lorries)**: Responsible for **15% of crash-related deaths**, displaying high severity rates due to large mass differentials.
* **Other Vehicles (Buses/Auto-Rickshaws)**: Represent the remaining **10–15%** of recorded accident statistics.

---

## 4. Actionable Infrastructure & Policy Recommendations

### 1. Retrofit Infrastructure for Two-Wheeler Safety (Vulnerable Road Users)
* **Rationale**: Two-wheelers account for **44.49%** of crashes and **42.46%** of deaths.
* **Action**: Construct dedicated motorcycle lanes on high-volume urban corridors and implement skid-resistant road surfacing at high-risk intersections in Coimbatore and Chennai.

### 2. Mandate Point-to-Point Speed Enforcement on Highway Corridors
* **Rationale**: Speeding remains a primary driver of crash severity, contributing to the rising lethality index (peaking at 29.2%).
* **Action**: Deploy point-to-point average speed cameras on national highways (such as NH-44 through Krishnagiri) to enforce speed limits on interstate commercial vehicles and cars.

### 3. Establish Emergency Trauma Units in High-Risk Rural Districts
* **Rationale**: High risk ratios in rural highway corridors (Tiruvannamalai at **36.43%**, Ariyalur at **32.53%**) are exacerbated by a lack of local emergency medical response.
* **Action**: Deploy mobile trauma units at 25-kilometer intervals along highway corridors in these districts to reduce transport times during the critical "Golden Hour."

---

## 5. Recommended Visualizations for Stakeholders
* **Dual-Axis Line Chart**: Plotting total accidents (left axis) against the mortality ratio (right axis) over the 1993–2025 timeline to highlight the rising severity trend.
* **Grouped Bar Chart**: Displaying Accidents vs. Deaths by District to highlight high-severity corridors (Tiruvannamalai) versus high-volume urban zones (Chennai).
* **Pie/Donut Chart**: Showing the percentage share of accidents and fatalities by vehicle type to highlight vulnerable road users.
