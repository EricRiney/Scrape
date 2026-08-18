from typing import Dict, List


def bucket_candidates(feature_vector: dict, reference_vectors: List[dict]) -> List[dict]:
    """Return a simple candidate set.

    Real implementation will narrow by key, mode, tempo, and other feature bands.
    """
    return reference_vectors


def calculate_similarity(user_features: Dict, reference_features: Dict) -> float:
    """Return a simple deterministic similarity score as a placeholder."""
    return 0.81
