import tkinter as tk
from tkinter import messagebox
from db_connection import connect_to_db
from tdee_calculator import calculate_tdee
from meal_recommendation import generate_meal_plan, save_meal_plan
from data_visualization import plot_calorie_trend, plot_macronutrient_distribution

# Initialize main window
root = tk.Tk()
root.title("Personalized Diet Recommendation System")
root.geometry("600x600")
root.configure(bg="#e3f2fd")  # Light blue background

# Styling
HEADER_FONT = ("Arial", 16, "bold")
LABEL_FONT = ("Arial", 12)
BUTTON_FONT = ("Arial", 12, "bold")
BUTTON_COLOR = "#007BFF"
BUTTON_TEXT_COLOR = "white"

# Title Label
tk.Label(root, text="Diet Recommendation System", font=HEADER_FONT, bg="#e3f2fd", fg="#0d47a1").pack(pady=20)

# Function to calculate TDEE
def calculate_tdee_gui():
    user_id = entry_user_id.get()
    
    if not user_id.isdigit():
        messagebox.showerror("Error", "Please enter a valid User ID")
        return
    
    conn = connect_to_db()
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
        user = cursor.fetchone()
        conn.close()

        if user:
            tdee = calculate_tdee(user)
            messagebox.showinfo("TDEE Result", f"User {user['name']} has a TDEE of {tdee} kcal/day")
        else:
            messagebox.showerror("Error", "User not found")

# Function to generate meal plan
def generate_meal_plan_gui():
    user_id = entry_user_id.get()
    
    if not user_id.isdigit():
        messagebox.showerror("Error", "Please enter a valid User ID")
        return

    conn = connect_to_db()
    if conn:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
        user = cursor.fetchone()
        conn.close()

        if user:
            meal_plan = generate_meal_plan(user)
            save_meal_plan(user["user_id"], meal_plan)
            messagebox.showinfo("Meal Plan Generated", f"Meal Plan Saved for {user['name']}")
        else:
            messagebox.showerror("Error", "User not found")

# Function to show calorie trends
def show_calorie_trend():
    plot_calorie_trend()

# Function to show macronutrient distribution
def show_macronutrient_distribution():
    plot_macronutrient_distribution()

# User ID Input Field
tk.Label(root, text="Enter User ID:", font=LABEL_FONT, bg="#e3f2fd").pack(pady=5)
entry_user_id = tk.Entry(root, font=LABEL_FONT, width=30)
entry_user_id.pack(pady=5)

# Buttons
buttons = [
    ("Calculate TDEE", calculate_tdee_gui),
    ("Generate Meal Plan", generate_meal_plan_gui),
    ("View Calorie Trend", show_calorie_trend),
    ("View Macronutrient Distribution", show_macronutrient_distribution)
]

for text, command in buttons:
    tk.Button(root, text=text, command=command, font=BUTTON_FONT, bg=BUTTON_COLOR, fg=BUTTON_TEXT_COLOR, padx=10, pady=5, relief=tk.RAISED).pack(pady=10)

# Run the GUI
root.mainloop()
