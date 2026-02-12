import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from db_connection import connect_to_db

def fetch_meal_data():
    """ Fetch meal plan and food data from MySQL """
    conn = connect_to_db()
    if conn:
        query = """
        SELECT mp.user_id, u.name, mp.meal_date, f.food_name, f.calories, f.protein, f.carbs, f.fats
        FROM meal_plan mp
        JOIN users u ON mp.user_id = u.user_id
        JOIN food_items f ON f.food_name IN (mp.breakfast, mp.lunch, mp.dinner, mp.snack);
        """
        df = pd.read_sql(query, conn)
        conn.close()
        return df

# Test function
if __name__ == "__main__":
    meal_data = fetch_meal_data()
    print(meal_data.head())
    
def plot_calorie_trend():
    """ Plot user calorie intake trend over time """
    df = fetch_meal_data()
    
    plt.figure(figsize=(10, 5))
    sns.lineplot(data=df, x="meal_date", y="calories", hue="name", marker="o")
    plt.title("Calorie Intake Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Calories Consumed")
    plt.xticks(rotation=45)
    plt.legend(title="Users")
    plt.show()

if __name__ == "__main__":
    plot_calorie_trend()

def plot_macronutrient_distribution():
    """ Plot macronutrient breakdown for users """
    df = fetch_meal_data()
    
    plt.figure(figsize=(8, 5))
    df_grouped = df.groupby("name")[["protein", "carbs", "fats"]].sum()
    df_grouped.plot(kind="bar", stacked=True, colormap="viridis", figsize=(10, 6))
    
    plt.title("Macronutrient Breakdown by User")
    plt.xlabel("User")
    plt.ylabel("Total Intake (grams)")
    plt.legend(title="Macronutrients")
    plt.xticks(rotation=45)
    plt.show()

if __name__ == "__main__":
    plot_macronutrient_distribution()

