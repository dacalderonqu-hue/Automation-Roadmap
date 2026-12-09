import pandas as pd
from pathlib import Path
from datetime import datetime

from src.logger import get_logger


logger = get_logger(__name__)

REPORT_DIR = Path(__file__).resolve().parent.parent / "reports"

REPORT_DIR.mkdir(exist_ok=True)

def generate_ingestion_report(
    results: dict,
    total_retrieved: int
) -> Path:
    timestamp = datetime.now()

    report_data = {
    "execution_time": [timestamp.strftime("%Y-%m-%d %H:%M:%S")],
    "total_retrieved": [total_retrieved],
    "inserted": [results["inserted"]],
    "skipped": [results["skipped"]],
    "invalid": [results["invalid"]],
    }

    dataframe = pd.DataFrame(report_data)

    filename = f"ingestion_report_{timestamp.strftime('%Y%m%d_%H%M%S')}.csv"

    report_path = REPORT_DIR / filename

    dataframe.to_csv(report_path, index=False)

    logger.info("Ingestion report generated: %s", report_path)

    return report_path