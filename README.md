# Student Performance EDA & Duka Board Visual Report

## Project Summary
This repository contains two analytics engagements. 
**Engagement 1:** Explored a synthetic dataset of 1,200 students to identify which learners are at risk of poor performance and what factors (like attendance and study hours) are associated with better results. 
**Engagement 2:** Analyzed Duka Electronics sales data to create a visual board report and a live dashboard, providing actionable recommendations for where the CEO should focus for the second half of 2026.

## How to Run
1. ## How to Run
1. Run `python generate_data.py` to generate the raw `student_performance.csv` and `duka_sales.csv` files.
2. Open `student_eda.ipynb` to view the full Exploratory Data Analysis (EDA) for the students, as well as the code that generated the Duka visual charts.
3. View the live dashboard and report in `dashboard.md`.

## Five Key EDA Insights
1. **School Type Gap:** Private school students score significantly higher on average than Public school students.
2. **Attendance Matters:** Students with high attendance rates score much higher than those with low attendance.
3. **At-Risk Counties:** Kiambu has the highest percentage of learners in the "At Risk" performance band.
4. **Correlation:** Attendance rate has a stronger correlation with average score than study hours.
5. **Predictive Power:** Study hours only explain a small percentage of the variance in scores, proving that other factors (like school environment) play a larger role.

## Board Summary 
The first half of 2026 has been strong, driven heavily by our Nairobi branch. However, we are leaving money on the table. Our analysis shows that Laptops are our highest revenue-generating product, but they are mostly sold in-store. To maximize revenue in Q3, the board should focus on two things: First, launch a targeted digital marketing campaign pushing premium laptops through our Online channel. Second, investigate the Mombasa branch, which is severely lagging in revenue compared to Nairobi. By shifting our focus to high-value online sales, we can boost margins without needing to open new physical stores. I recommend we reallocate 20% of the in-store marketing budget to online ads immediately.
