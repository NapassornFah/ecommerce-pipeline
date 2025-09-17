import pandas as pd
from pathlib import Path

try:
    DATA_DIR = Path(__file__).resolve().parent.parent / "data"
except NameError:
    DATA_DIR = Path().resolve() / "data"

def load_and_merge(train_file, test_file):
    dfs = []
    for f in [train_file, test_file]:
        if f.exists():
            print(f"Loading: {f}")
            dfs.append(pd.read_csv(f))
        else:
            print(f"Warning: File not found -> {f}")
    if dfs:
        merged_df = pd.concat(dfs, ignore_index=True)
        print(f"Merged shape: {merged_df.shape}")
        return merged_df
    else:
        print("No files found for this dataset. Returning empty DataFrame.")
        return pd.DataFrame()

def extract_all(custom_data_dir=None):
    # ถ้ามี custom_data_dir ให้ใช้ ไม่งั้นใช้ DATA_DIR
    data_dir = custom_data_dir if custom_data_dir else DATA_DIR
    print(f"Using data directory: {data_dir}")
    
    customers = load_and_merge(data_dir / "train" / "df_Customers.csv", 
                               data_dir / "test" / "df_Customers.csv")
    
    orders = load_and_merge(data_dir / "train" / "df_Orders.csv",
                            data_dir / "test" / "df_Orders.csv")
    
    order_items = load_and_merge(data_dir / "train" / "df_OrderItems.csv",
                                 data_dir / "test" / "df_OrderItems.csv")
    
    payments = load_and_merge(data_dir / "train" / "df_Payments.csv",
                              data_dir / "test" / "df_Payments.csv")
    
    products = load_and_merge(data_dir / "train" / "df_Products.csv",
                              data_dir / "test" / "df_Products.csv")
    
    return {
        "customers": customers,
        "orders": orders,
        "order_items": order_items,
        "payments": payments,
        "products": products
    }

if __name__ == "__main__":
    data_frames = extract_all()
    print("\nDataset Summary:")
    for k, v in data_frames.items():
        print(f"{k}: {v.shape}")