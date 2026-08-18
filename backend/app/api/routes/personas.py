from fastapi import APIRouter

from app.schemas.persona import PersonaDetail, PersonaSummary

router = APIRouter(prefix='/api/personas', tags=['personas'])


@router.get('', response_model=list[PersonaSummary])
async def list_personas():
    return [
        {
            'id': 'demo-persona-1',
            'name': 'Madlib',
            'description': 'Dusty, sample-heavy, jazz-inflected producer profile',
            'active': True,
        }
    ]


@router.get('/{persona_id}', response_model=PersonaDetail)
async def get_persona(persona_id: str):
    return {
        'id': persona_id,
        'name': 'Madlib',
        'description': 'Dusty, sample-heavy, jazz-inflected producer profile',
        'track_count': 100,
        'created_at': '2026-08-17T00:00:00Z',
    }


@router.get('/{persona_id}/tracks')
async def get_persona_tracks(persona_id: str):
    return {
        'tracks': [
            {'id': 'demo-track-1', 'title': 'Track A', 'album': 'Demo Album', 'year': 2004},
            {'id': 'demo-track-2', 'title': 'Track B', 'album': 'Demo Album', 'year': 2007},
        ]
    }
