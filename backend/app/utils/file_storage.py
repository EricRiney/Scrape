from pathlib import Path


def temporary_upload_path(file_name: str) -> str:
    return str(Path('/tmp') / file_name)
