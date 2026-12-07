import pandas as pd
from unittest.mock import patch, Mock

from src.api_client import APIClient
from src.data_processor import DataProcessor
from src.report_generator import ReportGenerator


def test_complete_reporting_pipeline(tmp_path):

    # 1. Simulate API response
    mock_response = Mock()

    mock_response.json.return_value = [
        {
            "id": 1,
            "userId": 1,
            "title": " First post ",
            "body": " First body "
        },
        {
            "id": 1,
            "userId": 1,
            "title": "Duplicate post",
            "body": "Duplicate body"
        },
        {
            "id": 2,
            "userId": 2,
            "title": "Second post",
            "body": "Second body"
        }
    ]

    with patch(
        "src.api_client.requests.get",
        return_value=mock_response
    ):

        # 2. Retrieve API data
        client = APIClient("https://example.com")
        records = client.get("/posts")

    # 3. Process data
    processor = DataProcessor(records)
    clean_data = processor.clean_data()

    # 4. Generate report
    generator = ReportGenerator(
        output_directory=tmp_path
    )

    report_path = generator.generate_csv(clean_data)

    # 5. Validate complete pipeline
    assert len(records) == 3
    assert len(clean_data) == 2
    assert report_path.exists()

    exported_data = pd.read_csv(report_path)

    assert len(exported_data) == 2
    assert exported_data["id"].tolist() == [1, 2]
    assert exported_data.iloc[0]["title"] == "First post"