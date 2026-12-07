import pandas as pd

class DataProcessor:
    def __init__(self, records):
        self.records = records
    
    def to_dataframe(self):
        if not self.records:
            return pd.DataFrame()
        df = pd.DataFrame(self.records)
        return df
    
    def clean_data(self):
        df = self.to_dataframe()

        if df.empty:
            return df

        # Remove records with missing 'id' values and duplicates based on 'id'
        df = df.dropna(subset=['id'])
        df = df.drop_duplicates(subset=['id'])

        # Select only the relevant columns
        df = df[['id', 'userId', 'title', 'body']]

        # Normalize the 'title' and 'body' fields by stripping whitespace
        df['title'] = df['title'].str.strip()
        df['body'] = df['body'].str.strip()

        return df.reset_index(drop=True) # Reset index after cleaning
