import mysql.connector

# Function to establish connection
def connect_to_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",      # Change if using a remote server
            user="root",           # Your MySQL username
            password="7300805919",  # Your MySQL password
            database="diet_recommendation"
        )
        if conn.is_connected():
            print("Connected to MySQL database successfully!")
        return conn
    except mysql.connector.Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

# Test the connection
if __name__ == "__main__":
    db = connect_to_db()
    if db:
        db.close()
