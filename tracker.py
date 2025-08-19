import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import random
import datetime


class FitnessTracker:
    def __init__(self):
        self.data = pd.DataFrame()

    # 1. User Input + Validation (Control Structures + Arrays)
    def log_activity(self, date, activity_type, duration, calories):
        """Log a single user activity with validation"""
        if duration <= 0 or calories <= 0:  # Validation
            print("Duration and calories must be positive numbers!")
            return

        new_entry = pd.DataFrame([[date, activity_type, duration, calories]],
                                 columns=["Date", "Activity", "Duration", "Calories"])
        self.data = pd.concat([self.data, new_entry], ignore_index=True)
        print(f"Activity '{activity_type}' logged successfully!")

    # 2. Generate sample dataset (NumPy + Pandas)
    def generate_sample_data(self, num_entries=150):
        activities = ["Running", "Walking", "Cycling", "Swimming", "Yoga", "Strength Training"]
        base_date = datetime.date.today() - datetime.timedelta(days=num_entries)
        records = []

        for i in range(num_entries):
            date = base_date + datetime.timedelta(days=i)
            activity = random.choice(activities)
            duration = random.randint(20, 120)
            calories = round(duration * random.uniform(5, 12), 2)
            records.append([date, activity, duration, calories])

        self.data = pd.DataFrame(records, columns=["Date", "Activity", "Duration", "Calories"])
        self.data["Calories/Minute"] = self.data["Calories"] / self.data["Duration"]
        print(f"Sample dataset with {num_entries} entries generated!")

    # 3. Metrics & Analysis
    def calculate_metrics(self):
        if self.data.empty:
            print("No data available. Add or generate data first!")
            return None

        total_calories = self.data["Calories"].sum()
        avg_duration = self.data["Duration"].mean()
        activity_freq = self.data["Activity"].mode()[0]

        return {
            "Total Calories Burned": total_calories,
            "Average Workout Duration": avg_duration,
            "Most Frequent Activity": activity_freq
        }

    # 4. Filter activities (OOP + Pandas)
    def filter_activities(self, activity_type=None, start_date=None, end_date=None):
        df = self.data.copy()
        if activity_type:
            df = df[df["Activity"] == activity_type]
        if start_date:
            df = df[pd.to_datetime(df["Date"]) >= pd.to_datetime(start_date)]
        if end_date:
            df = df[pd.to_datetime(df["Date"]) <= pd.to_datetime(end_date)]

        print(f"Filtered dataset with {len(df)} records")
        return df

    # 5. Summary Report
    def generate_report(self):
        metrics = self.calculate_metrics()
        if metrics:
            print("\nFITNESS REPORT")
            print("-" * 30)
            for key, value in metrics.items():
                if isinstance(value, float):
                    print(f"{key}: {value:.2f}")
                else:
                    print(f"{key}: {value}")

    # 6. Dashboard Visualization
    def visualize_dashboard(self):
        if self.data.empty:
            print("No data available. Generate first!")
            return

        df = self.data.copy()
        df["Date"] = pd.to_datetime(df["Date"])

        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle("Personal Fitness Tracker Dashboard", fontsize=16, fontweight="bold")

        # Bar Chart: Total time per activity
        totals = df.groupby("Activity")["Duration"].sum().sort_values(ascending=False)
        sns.barplot(x=totals.index, y=totals.values, ax=axes[0, 0], palette="viridis")
        axes[0, 0].set_title("Total Time per Activity")
        axes[0, 0].tick_params(axis='x', rotation=20)

        # Line Graph: Calories burned over time
        daily = df.groupby("Date")["Calories"].sum().reset_index()
        sns.lineplot(data=daily, x="Date", y="Calories", marker="o", ax=axes[0, 1], color="red")
        axes[0, 1].set_title("Calories Burned Over Time")

        # Pie Chart: Activity distribution
        activity_counts = df["Activity"].value_counts()
        axes[1, 0].pie(activity_counts.values, labels=activity_counts.index, autopct="%1.2f%%", startangle=90)
        axes[1, 0].set_title("Activity Distribution")

        # Heatmap: Correlation
        corr = df[["Duration", "Calories", "Calories/Minute"]].corr()
        sns.heatmap(corr, annot=True, cmap="coolwarm", ax=axes[1, 1])
        axes[1, 1].set_title("Correlation Heatmap")

        plt.tight_layout(rect=[0, 0, 1, 0.96])
        plt.show()


# -------------------------------
# Main Program (Menu)
# -------------------------------
if __name__ == "__main__":
    tracker = FitnessTracker()

    while True:
        print("\n=== FITNESS TRACKER MENU ===")
        print("1. Generate Sample Data")
        print("2. Log a New Activity (Manual Input)")
        print("3. Show First 10 Records")
        print("4. Show Fitness Report")
        print("5. Filter Activities")
        print("6. Show Dashboard")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            tracker.generate_sample_data()
        elif choice == "2":
            date = input("Enter date (YYYY-MM-DD): ")
            activity = input("Enter activity type: ")
            duration = int(input("Enter duration (minutes): "))
            calories = float(input("Enter calories burned: "))
            tracker.log_activity(date, activity, duration, calories)
        elif choice == "3":
            print(tracker.data.head(10))
        elif choice == "4":
            tracker.generate_report()
        elif choice == "5":
            act = input("Filter by activity (or leave blank): ") or None
            start = input("Start date (YYYY-MM-DD or blank): ") or None
            end = input("End date (YYYY-MM-DD or blank): ") or None
            print(tracker.filter_activities(act, start, end))
        elif choice == "6":
            tracker.visualize_dashboard()
        elif choice == "7":
            print("Exiting... Stay fit!")
            break
        else:
            print("Invalid choice. Try again!")
