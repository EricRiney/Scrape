from typing import List


def generate_feedback(similarity_results: List[dict]) -> List[dict]:
    return [
        {
            'category': 'timbre',
            'feature': 'brightness',
            'direction': 'too_bright',
            'magnitude': 0.18,
            'confidence': 0.82,
            'explanation': 'Your track is brighter than the closest producer matches in this tempo band.',
            'suggested_change': 'Reduce top-end energy and increase low-mid warmth.',
        }
    ]
