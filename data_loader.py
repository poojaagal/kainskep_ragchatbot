import os
import sys
from urllib.parse import quote_plus
from dotenv import load_dotenv
from sqlalchemy import create_engine
import pandas as pd

# Load variables from .env if present
load_dotenv()

# Read DB credentials from environment variables for safety
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME", "personal_chatbot")

if not DB_PASSWORD:
    sys.exit(
        "Error: DB_PASSWORD environment variable is not set. Create a .env file or set DB_PASSWORD and re-run the script. See .env.example for required keys."
    )

try:
    # Use SQLAlchemy engine (preferred by pandas for better robustness)
    pwd = quote_plus(DB_PASSWORD)  # safely escape special characters in password
    engine = create_engine(f"mysql+mysqlconnector://{DB_USER}:{pwd}@{DB_HOST}/{DB_NAME}")
except Exception as err:
    print("Database engine creation failed:", err)
    print("\nQuick checks:")
    print("- Confirm DB_HOST, DB_USER, DB_PASSWORD, DB_NAME environment variables are correct.")
    print("- Ensure the MySQL user has access rights to the database and host (GRANT privileges).")
    print("- If using root, consider creating a dedicated user and granting privileges.")
    print("- Test connection manually: mysql -u<user> -p -h <host> <database>")
    sys.exit(1)

query = """
SELECT 
    c.full_name,
    c.city,
    c.country,
    o.order_date,
    o.order_status,
    p.product_name,
    p.category,
    oi.quantity,
    oi.item_price
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id;
"""

df = pd.read_sql(query, engine)

df.to_csv("ecommerce_data.csv", index=False)
print("Data successfully loaded and saved to ecommerce_data.csv")
