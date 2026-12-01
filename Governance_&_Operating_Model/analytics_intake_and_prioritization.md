# Analytics Intake & Prioritization Matrix

To protect engineering and analytics capacity from low-value ad-hoc requests, all incoming work is scored using a **Weighted Value vs. Effort Framework**.

## Scoring Criteria (1–5 Scale)
1. **Strategic Alignment (40%)**: Directly supports a board/executive OKR.
2. **Financial / Operational Impact (30%)**: Quantifiable revenue upside, cost reduction, or risk mitigation.
3. **Audience & Scalability (20%)**: Reusable across multiple teams vs. single-user one-off.
4. **Data Readiness (10%)**: Availability and cleanliness of underlying source tables.

$$\text{Priority Score} = (0.4 \times \text{Strategy}) + (0.3 \times \text{Impact}) + (0.2 \times \text{Scale}) + (0.1 \times \text{Readiness})$$

## Service Level Agreements (SLAs)
* **Tier 1 (Critical / Automated Production)**: < 4-hour incident response; monitored via CI/CD alerts.
* **Tier 2 (Strategic Deep-Dive / New Mart)**: Scoped in bi-weekly sprint planning.
* **Tier 3 (Ad-Hoc Data Pull)**: Routed to certified self-service dashboards or handled during dedicated triage hours.