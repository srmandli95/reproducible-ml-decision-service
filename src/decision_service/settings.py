PROJECT_NAME = "Reproducible ML Decision Service"
TARGET_COLUMN = "Income_over_50k"

def project_metadata() -> dict[str, str]:
    return {
        "project_name": PROJECT_NAME,
        "target_column": TARGET_COLUMN,
    }