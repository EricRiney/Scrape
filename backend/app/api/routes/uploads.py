from fastapi import APIRouter, File, Form, HTTPException, UploadFile, status

from app.schemas.upload import UploadCreate, UploadDeleteResponse, UploadResponse, UploadStatusResponse

router = APIRouter(prefix='/api/uploads', tags=['uploads'])


@router.post('', response_model=UploadResponse)
async def create_upload(
    file: UploadFile = File(...),
    persona_id: str = Form(...),
    analysis_mode: str = Form('madlib_similarity'),
):
    if file.content_type not in {'audio/wav', 'audio/mpeg', 'audio/mp3'}:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Unsupported audio type')
    return {
        'upload_id': 'demo-upload-id',
        'status': 'queued',
        'message': 'File accepted and queued for analysis',
    }


@router.get('/{upload_id}', response_model=UploadStatusResponse)
async def get_upload(upload_id: str):
    return {
        'upload_id': upload_id,
        'status': 'processing',
        'file_name': 'demo_track.wav',
        'created_at': None,
    }


@router.delete('/{upload_id}', response_model=UploadDeleteResponse)
async def delete_upload(upload_id: str):
    return {'upload_id': upload_id, 'status': 'deleted'}
