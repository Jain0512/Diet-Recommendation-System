from db_connection import connect_to_db
from tdee_calculator import calculate_tdee
import random
from datetime import date

def get_food_items(diet_type, category, max_calories):
    """ Fetch food items from MySQL based on diet type and category """
    conn = connect_to_db()
    if conn:
        cursor = conn.cursor(dictionary=True)
        query = """
        SELECT * FROM food_items 
        WHERE diet_type = %s AND category = %s AND calories <= %s
        ORDER BY RAND() 
        LIMIT 1;
        """
        cursor.execute(query, (diet_type, category, max_calories))
        food = cursor.fetchone()
        conn.close()
        return food
    return None

def generate_meal_plan(user):
    """ Generate a meal plan based on user's TDEE and preferences """
    tdee = calculate_tdee(user)
    diet_type = user["dietary_preference"]

    # Meal calorie distribution
    meal_calories = {
        "Breakfast": tdee * 0.30,
        "Lunch": tdee * 0.35,
        "Dinner": tdee * 0.30,
        "Snack": tdee * 0.05
    }

    # Select meals
    meals = {}
    for category, max_cal in meal_calories.items():
        food = get_food_items(diet_type, category, max_cal)
        meals[category] = food["food_name"] if food else "No Meal Available"

    return meals

def save_meal_plan(user_id, meal_plan):
    """ Save meal plan in MySQL """
    conn = connect_to_db()
    if conn:
        cursor = conn.cursor()
        query = """
        INSERT INTO meal_plan (user_id, meal_date, breakfast, lunch, dinner, snack) 
        VALUES (%s, %s, %s, %s, %s, %s);
        """
        cursor.execute(query, (user_id, date.today(), meal_plan["Breakfast"], 
                               meal_plan["Lunch"], meal_plan["Dinner"], meal_plan["Snack"]))
        conn.commit()
        conn.close()
        print(f"Meal plan saved for User ID {user_id}")

# Generate meal plans for all users
def generate_meal_plans_for_all_users():
    conn = connect_to_db()
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users;")
        users = cursor.fetchall()
        conn.close()

        for user in users:
            meal_plan = generate_meal_plan(user)
            save_meal_plan(user["user_id"], meal_plan)
            print(f"Meal Plan for {user['name']}: {meal_plan}")

# Run meal plan generation
if __name__ == "__main__":
    generate_meal_plans_for_all_users()
