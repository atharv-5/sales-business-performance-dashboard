import pandas as pd
from sqlalchemy import create_engine
import numpy as np

# ----------------------------------------------------
# DATABASE CONFIGURATION (Update password if needed)
# ----------------------------------------------------
DB_USER = "postgres"
DB_PASSWORD = "Gimli23@"  # Replace with your PostgreSQL password
DB_HOST = "127.0.0.1"
DB_PORT = "5432"
DB_NAME = "sales_db"

def extract_data(file_path):
    """Extract raw dataset from CSV file."""
    print("📥 Extracting data from CSV...")
    df = pd.read_csv(file_path, encoding='latin1')
    return df

def transform_data(df):
    """Clean and transform dataset for SQL database insertion."""
    print("🧹 Cleaning and transforming data...")
    
    # 1. Standardize Column Names (lowercase and snake_case)
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace('-', '_')
    
    # 2. Convert Date columns to Datetime
    date_cols = [col for col in df.columns if 'date' in col]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors='coerce')
        
    # 3. Handle missing postal codes or null strings
    if 'postal_code' in df.columns:
        df['postal_code'] = df['postal_code'].fillna('00000').astype(str)
        
    # 4. Remove duplicate rows
    df = df.drop_duplicates()
    
    # 5. Create derived metric: Profit Margin (%)
    if 'sales' in df.columns and 'profit' in df.columns:
        df['profit_margin'] = np.where(df['sales'] > 0, (df['profit'] / df['sales']) * 100, 0)
        
    # 6. Create derived metric: Shipping Days
    if 'order_date' in df.columns and 'ship_date' in df.columns:
        df['shipping_days'] = (df['ship_date'] - df['order_date']).dt.days

    print(f"✅ Data cleaned successfully. Total Cleaned Records: {len(df)}")
    return df

def load_to_postgres(df, table_name="sales_data"):
    """Load cleaned DataFrame directly into PostgreSQL database table."""
    print(f"🚀 Connecting to PostgreSQL and inserting into '{table_name}'...")
    connection_string = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    engine = create_engine(connection_string)
    
    df.to_sql(table_name, engine, if_exists='replace', index=False)
    print("🎉 Data successfully loaded into PostgreSQL database!")

if __name__ == "__main__":
    # Update filepath to your downloaded dataset file inside data/raw/
    CSV_FILE_PATH = "data/raw/superstore_sales.csv" 
    
    try:
        data = extract_data(CSV_FILE_PATH)
        cleaned_data = transform_data(data)
        load_to_postgres(cleaned_data, table_name="sales_data")
    except Exception as e:
        print(f"⚠️ Notice: {e}")
        print("💡 Download your raw dataset into 'data/raw/' and update your DB_PASSWORD in this script before running.")
