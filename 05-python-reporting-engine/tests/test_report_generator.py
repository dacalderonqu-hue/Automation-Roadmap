import pandas as pd
import pytest

from src.report_generator import ReportGenerator


def test_generate_csv_creates_file(tmp_path):
    dataframe = pd.DataFrame([
        {
            "id": 1,
            "userId": 1,
            "title": "First post",
            "body": "First body"
        }
    ])

    generator = ReportGenerator(
        output_directory=tmp_path
    )

    report_path = generator.generate_csv(dataframe)

    assert report_path.exists()
    assert report_path.name == "processed_posts.csv"

    result = pd.read_csv(report_path)

    assert len(result) == 1
    assert result.iloc[0]["title"] == "First post"


def test_generate_csv_rejects_empty_dataframe(tmp_path):
    dataframe = pd.DataFrame()

    generator = ReportGenerator(
        output_directory=tmp_path
    )

    with pytest.raises(
        ValueError,
        match="Cannot generate a report from empty data."
    ):
        generator.generate_csv(dataframe)