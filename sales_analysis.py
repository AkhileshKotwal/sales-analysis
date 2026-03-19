import pandas as pd
import os 

def load_data(file_path):
    if os.path.exists(file_path):
        data = pd.read_csv(file_path)
        data.columns = data.columns.str.strip().str.lower()
        return data
    else:
        print("File not found. Please check the file path and try again.")
        return None

def validate_data(data):
    requried_columns = ['transaction_id', 'date', 'customer_id', 'customer_name', 'product', 'category', 'quantity', 'unit_price', 'revenue', 'region']
    missing = [co for co in requried_columns if co not in data.columns]

    if missing:
        raise ValueError(f"Coloumn is missing {missing}") 

def clean_data(data):
    data = data.copy()
    #Remove duplicate rows
    except_transaction_id = [co for co in data.columns if co != "transaction_id"]
    data = data.drop_duplicates(subset= except_transaction_id, keep = "first")
    #Remove duplicate transaction_d
    data = data.drop_duplicates(subset= "transaction_id" ,keep = "first")
    
    #Filling missing place
    data['unit_price'] = data['unit_price'].fillna(data.groupby('product')['unit_price'].transform('mean'))
    data['quantity']=data["quantity"].fillna(data.groupby("product")["quantity"].transform("median"))
    #Removing row with negative revenue
    data['revenue'] = data["revenue"].fillna(data["quantity"]*data["unit_price"])
    data = data[data["revenue"]>0]
    data['product'] = data['product'].fillna('Unknown')
    

    return data

def analyesi(data):
    result = data.groupby("category").agg(
    transaction_count =("transaction_id","count"),
    total_revenue = ("revenue","sum")
    ).reset_index()

    result["average"] = result["total_revenue"] / result["transaction_count"]

    return result

def save_point(data,file = "solution_analysis.csv"):
    data.to_csv(file,index= False)
    print(f"your file is safe in {file}")

def main():
     print("Ensure file has required columns in lowercase format.")
     file_path = input("Paste your file path here :- ").strip()

     data = load_data(file_path)

     validate_data(data)
     data_clean = clean_data(data)

     result =analyesi(data_clean)

     save_point(result)

if __name__ == "__main__":
    main()



