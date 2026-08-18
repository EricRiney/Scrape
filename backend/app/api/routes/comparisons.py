from fastapi import APIRouter

from app.schemas.comparison import ComparisonCreate, ComparisonResultsResponse, ComparisonRunResponse, ComparisonStatusResponse

router = APIRouter(prefix='/api/comparisons', tags=['comparisons'])


@router.post('', response_model=ComparisonRunResponse)
async def create_comparison(payload: ComparisonCreate):
    return {'comparison_run_id': 'demo-run-id', 'status': 'queued'}


@router.get('/{comparison_run_id}', response_model=ComparisonStatusResponse)
async def get_comparison_status(comparison_run_id: str):
    return {'comparison_run_id': comparison_run_id, 'status': 'complete', 'similarity_tiers': 5}


@router.get('/{comparison_run_id}/results', response_model=ComparisonResultsResponse)
async def get_comparison_results(comparison_run_id: str):
    return {
        'comparison_run_id': comparison_run_id,
        'results': [
            {
                'reference_track_id': 'demo-track-1',
                'title': 'Track A',
                'similarity_score': 0.88,
                'tier': 'tier_1',
                'key_distance': 0.12,
                'tempo_distance': 0.08,
                'timbre_distance': 0.2,
            }
        ],
    }


@router.get('/{comparison_run_id}/feedback')
async def get_feedback(comparison_run_id: str):
    return {
        'feedback': [
            {
                'category': 'timbre',
                'feature': 'brightness',
                'direction': 'too_bright',
                'magnitude': 0.18,
                'confidence': 0.82,
                'explanation': 'Your upload is brighter than the closest Madlib matches in this tempo band.',
                'suggested_change': 'Reduce top-end energy and add more low-mid warmth.',
            }
        ]
    }
