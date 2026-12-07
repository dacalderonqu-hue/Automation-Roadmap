from pathlib import Path

class ReportGenerator:
    def __init__(self, output_directory="reports"):
        ''' Initializes the ReportGenerator with the specified output directory. '''
        self.output_directory = Path(output_directory)
        self.output_directory.mkdir(
            parents=True, # create parent directories if they don't exist 
            exist_ok=True # do not raise an error if the directory already exists
        )

    def generate_csv(self, dataframe, filename="processed_posts.csv"):
        ''' Generates a CSV report from a pandas DataFrame. '''
        if dataframe.empty:
            raise ValueError("Cannot generate a report from empty data.")
        output_path = self.output_directory / filename
        dataframe.to_csv(output_path, index=False)
        return output_path