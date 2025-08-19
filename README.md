# 🏃 Personal Fitness Tracker (Python Project)
## 📌 Overview
This is a **menu-driven Python application** that acts as a **Personal Fitness Tracker**.  
It allows users to:
- Generate sample fitness data.
- Log new activities (manual input).
- Filter activities based on type or date range.
- Generate summary reports with metrics.
- Visualize data with a **dashboard (bar chart, line chart, pie chart, heatmap)**.

The project integrates **Python fundamentals, OOPS, Pandas, NumPy, Matplotlib, and Seaborn** to show real-world data analysis.

---

## ⚙️ Features
1. **Log Activity**  
   - User can enter activity type, duration, and calories burned.  
   - Validation ensures positive values for duration & calories.  

2. **Generate Sample Data**  
   - Creates 150+ records of random fitness data.  
   - Includes multiple activity types (Running, Walking, Yoga, etc.).  

3. **Metrics & Analysis**  
   - Total calories burned.  
   - Average workout duration.  
   - Most frequent activity.  

4. **Filter Activities**  
   - By activity type.  
   - By start and end dates.  

5. **Reports**  
   - Prints a simple summary of metrics.  

6. **Dashboard Visualization**  
   - **Bar chart:** Total time spent per activity.  
   - **Line chart:** Calories burned over time.  
   - **Pie chart:** Distribution of activities.  
   - **Heatmap:** Correlation between duration, calories, and calories/minute.  

---

## 🛠️ Tech Stack
- **Python 3.x**
- **Libraries:**
  - `pandas`
  - `numpy`
  - `matplotlib`
  - `seaborn`
  - `datetime`
  - `random`

---

## ▶️ How to Run
1. Install requirements:
   ```bash
   pip install pandas numpy matplotlib seaborn

2. Run the script:

python tracker.py

3. Follow the menu options:
=== FITNESS TRACKER MENU ===
1. Generate Sample Data
2. Log a New Activity
3. Show First 10 Records
4. Show Fitness Report
5. Filter Activities
6. Show Dashboard
7. Exit
