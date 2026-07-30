from decision_service.settings import project_metadata


def test_project_metadata_contains_project_name() -> None:
    metadata = project_metadata()

    assert metadata["project_name"] == "Reproducible ML Decision Service"

def test_project_metadata_contains_target_column() -> None:
    metadata = project_metadata()

    assert metadata["target_column"] == "Income_over_50k"