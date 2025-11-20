import sys
import os
import pandas as pd
from pathlib import Path

# ---------------------------------------------------------
# PATH SETUP
# ---------------------------------------------------------
# This ensures Python can find 'functions.py' inside the src folder
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)

# Import specific functions from your functions.py
from functions import (
    load_data, 
    clean_data, 
    summarize_by_type, 
    customer_report,
    plot_monthly_trends,
    get_average_sales_by_payment_type,
    get_top_customers
)

# Define where reports will be saved (project_root/output)
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"

def save_dict_to_csv(data: dict, filename: str, headers: list):
    """Helper function to save a dictionary to a CSV file."""
    try:
        # Convert dict items to a DataFrame
        df = pd.DataFrame(list(data.items()), columns=headers)
        file_path = OUTPUT_DIR / filename
        df.to_csv(file_path, index=False)
        print(f"   [Saved CSV] {filename}")
    except Exception as e:
        print(f"   [Error] Could not save {filename}: {e}")

def main():
    print("==========================================")
    print("   FINANCIAL TRANSACTIONS SUMMARY TOOL    ")
    print("==========================================\n")

    # 0. Setup Output Directory
    OUTPUT_DIR.mkdir(exist_ok=True)

    # 1. Load & Clean Data (US#1 & US#2)
    print("--- [Step 1] Loading Data ---")
    try:
        df_raw = load_data()
        df = clean_data(df_raw)
        print("Data ready for analysis.\n")
    except Exception as e:
        print(f"CRITICAL ERROR: {e}")
        return # Stop program if data fails to load

    # 2. US#3: Total Sales by Type
    print("--- [US-3] Total Sales by Payment Type ---")
    totals = summarize_by_type(df)
    save_dict_to_csv(totals, "us3_sales_by_type.csv", headers=["Payment_Type", "Total_Sales"])
    print("\n")

    # 3. US#6: Payment Method Size Analysis
    print("--- [US-6] Payment Method Size Analysis ---")
    averages = get_average_sales_by_payment_type(df)
    save_dict_to_csv(averages, "us6_avg_sales_by_type.csv", headers=["Payment_Type", "Average_Amount"])
    print("\n")

    # 4. US#5: Monthly Sales Trend (Chart)
    print("--- [US-5] Monthly Sales Trend (Chart) ---")
    try:
        # Your functions.py handles the saving of the PNG internally
        plot_monthly_trends(df)
        print("   [Note] Chart saved to output/monthly_trends.png")
    except Exception as e:
        print(f"   [Error] Could not generate plot: {e}")
    print("\n")

    # 5. US#7: Top 10 VIP Customers
    print("--- [US-7] Top 10 VIP Customers ---")
    top_10 = get_top_customers(df, n=10)
    
    # Print to console without index
    print(top_10.to_string(index=False))
    
    # Save to CSV
    file_path = OUTPUT_DIR / "us7_top_10_customers.csv"
    top_10.to_csv(file_path, index=False)
    print(f"   [Saved CSV] us7_top_10_customers.csv")
    print("\n")

    # 6. US#4: Single Customer Report (INTERACTIVE)
    print("--- [US-4] Interactive Customer Report ---")
    try:
        user_input = input(">> Please enter a Customer ID (e.g., 926) or press Enter to skip: ")
        
        if user_input.strip():
            customer_id = int(user_input)
            report = customer_report(df, customer_id)
            
            if "error" in report:
                print(f"   [Result] {report['error']}")
            else:
                print(f"   Report for Customer {customer_id}:")
                for k, v in report.items():
                    print(f"     - {k.capitalize()}: ${v:,.2f}")
                
                # Save specific customer report
                filename = f"us4_customer_{customer_id}_report.csv"
                save_dict_to_csv(report, filename, headers=["Metric", "Value"])
        else:
            print("   Skipped.")

    except ValueError:
        print("   [Error] Invalid input. Please enter a numeric Customer ID.")
    print("\n")

    print("==========================================")
    print("          ANALYSIS COMPLETE               ")
    print(f"   All files saved to: {OUTPUT_DIR}")
    print("==========================================")

if __name__ == "__main__":
    main()