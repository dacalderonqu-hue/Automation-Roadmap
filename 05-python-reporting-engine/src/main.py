import logging
from src.api_client import APIClient
from src.data_processor import DataProcessor
from src.report_generator import ReportGenerator

logging.basicConfig(
    filename="logs/reporting_engine.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
    )

logger = logging.getLogger(__name__)

def main():
    '''Main function to execute the reporting engine workflow:
    '''
    logger.info("Reporting engine started.")

    try:
        # 1. Fetch data from the API
        client = APIClient(
            base_url="https://jsonplaceholder.typicode.com"
            #base_url="https://invalid-api-address.example" #Just for simulating a connection error
        )
        records = client.get("/posts")
        logger.info("Successfully retrieved %s records.", len(records))
        # 2. Process the retrieved data
        processor = DataProcessor(records)
        clean_data = processor.clean_data()
        logger.info("Successfully processed %s records.", len(clean_data))
        # 3. Generate the CSV report
        report_generator = ReportGenerator()
        report_path = report_generator.generate_csv(clean_data)
        logger.info("Report generated successfully: %s", report_path)
        # 4. Display execution summary
        print(f"Original records: {len(records)}")
        print(f"Processed records: {len(clean_data)}")
        print(f"Report generated: {report_path}")
        logger.info("Reporting engine completed successfully.")
    except Exception:
        logger.exception("Reporting engine failed.")
        raise
if __name__ == "__main__":
    main()
