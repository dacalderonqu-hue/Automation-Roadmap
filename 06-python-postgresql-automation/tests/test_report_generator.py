
import pandas as pd

from src.report_generator import generate_ingestion_report


def test_generate_ingestion_report(tmp_path, monkeypatch):
    sample_results = {
        "inserted": 5,
        "skipped": 95,
        "invalid": 0,
    }

    monkeypatch.setattr(
        "src.report_generator.REPORT_DIR",
        tmp_path
    )

    report_path = generate_ingestion_report(
        sample_results,
        total_retrieved=100
    )

    assert report_path.exists()
    assert report_path.parent == tmp_path

    dataframe = pd.read_csv(report_path)

    assert dataframe.loc[0, "total_retrieved"] == 100
    assert dataframe.loc[0, "inserted"] == 5
    assert dataframe.loc[0, "skipped"] == 95
    assert dataframe.loc[0, "invalid"] == 0
