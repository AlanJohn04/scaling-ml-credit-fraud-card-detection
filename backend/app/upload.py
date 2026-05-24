import pandas as pd
from sqlalchemy.orm import Session
from app.models import CreditCardTransaction

def upload_csv_to_db(db: Session, csv_file_path: str):
    # Read the CSV file into a DataFrame
    df = pd.read_csv(csv_file_path)
    print(df.columns)
    # Iterate through the DataFrame and create CreditCardTransaction objects
    for _, row in df.iterrows():
        transaction = CreditCardTransaction(
            time=float(row['Time']),
            amount=float(row['Amount']),
            
            v1=float(row['V1']),
            v2=float(row['V2']),
            v3=float(row['V3']),
            v4=float(row['V4']),
            v5=float(row['V5']),
           
            fraud=int(row['Class'])
        )
        db.add(transaction)

    # Commit the transactions to the database
    db.commit()