import os
from data_loader import DataLoader
from agent import FraudAgent
from utils import generate_session_id, get_user_context
import pandas as pd
from langfuse import Langfuse
from dotenv import load_dotenv

load_dotenv()

def main():
    # Set the path to the training data
    # Change this to your actual data directory
    train_dir = os.path.join("..", "..", "resources", "extracted", "Brave New World - train", "Brave New World - train")
    
    if not os.path.exists(train_dir):
        print(f"Directory not found: {train_dir}")
        return

    print(f"Loading data from {train_dir}...")
    loader = DataLoader(train_dir)
    all_data = loader.load_all()
    
    transactions = all_data["transactions"]
    print(f"Loaded {len(transactions)} transactions.")

    agent = FraudAgent()
    session_id = generate_session_id()
    print(f"Session ID: {session_id}")

    # Process first 5 transactions for demo
    fraud_ids = []
    
    for i, row in transactions.head(5).iterrows():
        transaction = row.to_dict()
        user_id = transaction["Sender ID"]
        
        print(f"[{i+1}/5] Analyzing transaction {transaction['Transaction ID']} for user {user_id}...")
        
        user_context = get_user_context(user_id, all_data)
        
        result = agent.analyze_transaction(transaction, user_context, session_id)
        print(f"Result: {result}")
        
        if result.startswith("FRAUD"):
            fraud_ids.append(transaction["Transaction ID"])

    # Output results in the required format
    with open("fraud_submission.txt", "w") as f:
        for fid in fraud_ids:
            f.write(f"{fid}\n")
            
    print(f"\nDetection complete. {len(fraud_ids)} fraudulent transactions found.")
    print("Results saved to fraud_submission.txt")

    # Flush langfuse traces
    langfuse_client = Langfuse(
        public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
        secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
        host=os.getenv("LANGFUSE_HOST", "https://challenges.reply.com/langfuse")
    )
    langfuse_client.flush()

if __name__ == "__main__":
    main()
