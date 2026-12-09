from src.report_generator import generate_ingestion_report


def main():
    sample_results = {
        "inserted": 5,
        "skipped": 95,
        "invalid": 0,
    }

    report_path = generate_ingestion_report(sample_results,total_retrieved=100)

    print(f"Report generated successfully: {report_path}")


if __name__ == "__main__":
    main()