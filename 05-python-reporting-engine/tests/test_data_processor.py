import pandas as pd

from src.data_processor import DataProcessor


def test_clean_data_removes_duplicates():
    records = [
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

    processor = DataProcessor(records)
    result = processor.clean_data()

    assert len(result) == 2
    assert result["id"].tolist() == [1, 2]


def test_clean_data_removes_missing_ids():
    records = [
        {
            "id": 1,
            "userId": 1,
            "title": "First post",
            "body": "First body"
        },
        {
            "id": None,
            "userId": 2,
            "title": "Invalid post",
            "body": "Invalid body"
        }
    ]

    processor = DataProcessor(records)
    result = processor.clean_data()

    assert len(result) == 1
    assert result["id"].tolist() == [1]


def test_clean_data_strips_whitespace():
    records = [
        {
            "id": 1,
            "userId": 1,
            "title": "  First post  ",
            "body": "  First body  "
        }
    ]

    processor = DataProcessor(records)
    result = processor.clean_data()

    assert result.iloc[0]["title"] == "First post"
    assert result.iloc[0]["body"] == "First body"