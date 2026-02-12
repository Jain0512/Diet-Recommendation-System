from db_connection import connect_to_db

def calculate_tdee(user):
    age = user["age"]
    weight = user["weight"]
    height = user["height"]
    gender = user["gender"]
    activity_level = user["activity_level"]
    goal = user["goal"]

    # Calculate BMR
    if gender == "Male":
        bmr = 88.36 + (13.4 * weight) + (4.8 * height) - (5.7 * age)
    else:  # Female or Other
        bmr = 447.6 + (9.2 * weight) + (3.1 * height) - (4.3 * age)

    # Adjust based on Activity Level
    activity_multiplier = {
        "Sedentary": 1.2,
        "Lightly Active": 1.375,
        "Moderately Active": 1.55,
        "Very Active": 1.725
    }
    tdee = bmr * activity_multiplier.get(activity_level, 1.2)  # Default to Sedentary if not found

    # Adjust based on Goal
    if goal == "Weight Loss":
        tdee -= 500
    elif goal == "Weight Gain":
        tdee += 500

    return round(tdee, 2)

# Fetch users from MySQL and calculate TDEE
def calculate_tdee_for_all_users():
    conn = connect_to_db()
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users;")
        users = cursor.fetchall()
        conn.close()

        for user in users:
            tdee = calculate_tdee(user)
            print(f"User {user['name']} (ID: {user['user_id']}) has a TDEE of {tdee} kcal/day.")

# Run the function to test
if __name__ == "__main__":
    calculate_tdee_for_all_users()
