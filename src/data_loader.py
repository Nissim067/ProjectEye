import pandas as pd
import json
import os

class DataLoader:
    def __init__(self, data_dir):
        self.data_dir = data_dir

    def load_transactions(self):
        path = os.path.join(self.data_dir, "transactions.csv")
        return pd.read_csv(path)

    def load_users(self):
        path = os.path.join(self.data_dir, "users.json")
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def load_locations(self):
        path = os.path.join(self.data_dir, "locations.json")
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def load_mails(self):
        path = os.path.join(self.data_dir, "mails.json")
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def load_sms(self):
        path = os.path.join(self.data_dir, "sms.json")
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def load_audio_files(self):
        audio_dir = os.path.join(self.data_dir, "audio")
        if os.path.exists(audio_dir):
            return os.listdir(audio_dir)
        return []

    def load_all(self):
        return {
            "transactions": self.load_transactions(),
            "users": self.load_users(),
            "locations": self.load_locations(),
            "mails": self.load_mails(),
            "sms": self.load_sms(),
            "audio": self.load_audio_files()
        }
