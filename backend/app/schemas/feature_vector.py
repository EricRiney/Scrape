from typing import Optional

from pydantic import BaseModel, Field


class FeatureVectorBase(BaseModel):
    tempo_bpm: Optional[float] = None
    tempo_confidence: Optional[float] = None
    key_class: Optional[int] = None
    mode: Optional[str] = None
    meter: Optional[str] = None
    spectral_centroid: Optional[float] = None
    spectral_rolloff: Optional[float] = None
    spectral_flatness: Optional[float] = None
    zero_crossing_rate: Optional[float] = None
    rms_energy: Optional[float] = None
    loudness_db: Optional[float] = None
    dynamic_range_db: Optional[float] = None
    mfcc_1: Optional[float] = None
    mfcc_2: Optional[float] = None
    mfcc_3: Optional[float] = None
    mfcc_4: Optional[float] = None
    mfcc_5: Optional[float] = None
    mfcc_6: Optional[float] = None
    chroma_0: Optional[float] = None
    chroma_1: Optional[float] = None
    chroma_2: Optional[float] = None
    chroma_3: Optional[float] = None
    chroma_4: Optional[float] = None
    chroma_5: Optional[float] = None
    chroma_6: Optional[float] = None
    chroma_7: Optional[float] = None
    chroma_8: Optional[float] = None
    chroma_9: Optional[float] = None
    chroma_10: Optional[float] = None
    chroma_11: Optional[float] = None
    harmonic_entropy: Optional[float] = None
    onset_density: Optional[float] = None
    beat_strength_std: Optional[float] = None
    swing_ratio: Optional[float] = None
    syncopation_score: Optional[float] = None
    rhythmic_complexity: Optional[float] = None
    transient_rate: Optional[float] = None
    sample_dustiness: Optional[float] = None
    low_mid_warmth: Optional[float] = None
    melodic_range: Optional[float] = None
    repetition_score: Optional[float] = None
    arrangement_density: Optional[float] = None
    feature_version: str = Field(default='v1.0')


class FeatureVectorCreate(FeatureVectorBase):
    pass
