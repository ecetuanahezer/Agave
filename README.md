# 🚀 Tile Sort: A/B Testing & Level Performance Analysis

This repository contains a comprehensive Data Science case study for the mobile game **Tile Sort**. The project focuses on evaluating A/B test variants, identifying level-specific friction points, and designing a scalable analytics dashboard concept.

## 📊 Executive Summary: Variant B Wins
After a detailed analysis of monetization, engagement, and long-term retention, **Variant B** is identified as the superior version for the game's sustainable growth.

---

## 🔍 Deep Dive Analysis

### 1. The Engagement vs. Monetization 
* **Monetization Efficiency:** Variant B is significantly more efficient, generating 18.3% more revenue per user than Variant A.
* **Ad Strategy:** Variant B’s success is driven by a denser ad frequency (~10% more Interstitials, ~16% more Rewarded Ads).
* **Retention Impact:** Surprisingly, this higher ad load did **not** hurt retention; Variant B users stayed longer.
* **Progression:** Variant A users progress faster (33.68 levels) but churn earlier, suggesting Variant B’s slower pace prevents players from "burning through" content too quickly.



### 2. Variant A: Level Performance & Churn Mechanics
* **Critical Difficulty:** Win rates frequently drop below the **30% threshold**, creating significant "bottleneck" levels.
* **The Churn Cliff:** A massive user churn spike occurs within the first **20 levels**, highlighting a need to optimize the First Time User Experience (FTUE).
* **Monetization Insight:** There is a weak negative correlation (**r = -0.27**) between difficulty and spending, suggesting a lack of "emergency" monetization triggers.
* **The Frustration Trap:** A strong positive correlation (**r = 0.68**) exists between high spending and churn.
    * *Finding:* Levels requiring high spend are where players are most likely to quit, suggesting "Sunk Cost Frustration".



### 3. Economy & Spending Archetypes
* **Dominant Sink:** `refresh_booster` dominates with a **40-60% spend share**, proving board management is the primary player priority.
* **Strategic Evolution:** Use of `magic_wand_booster` scales with progression (Levels 220+), showing increased tactical depth in late-game.
* **Non-Scaling Economy:** Average coin spend remains flat (~60 coins) from Level 20 to 350+, suggesting the economy does not scale with complexity.
