from datetime import datetime
from uuid import uuid4

from sqlalchemy import Boolean, DateTime, Double, Enum, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Artist(Base):
    __tablename__ = 'artists'

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    name: Mapped[str] = mapped_column(String, nullable=False)
    slug: Mapped[str] = mapped_column(String, nullable=False, unique=True)
    bio: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    personas: Mapped[list['Persona']] = relationship(back_populates='artist')


class Persona(Base):
    __tablename__ = 'personas'

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    artist_id: Mapped[str] = mapped_column(String(36), ForeignKey('artists.id'), nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(20), default='active', nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    artist: Mapped[Artist] = relationship(back_populates='personas')
    reference_tracks: Mapped[list['ReferenceTrack']] = relationship(back_populates='persona')


class ReferenceTrack(Base):
    __tablename__ = 'reference_tracks'

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    persona_id: Mapped[str] = mapped_column(String(36), ForeignKey('personas.id'), nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    album: Mapped[str | None] = mapped_column(String, nullable=True)
    release_year: Mapped[int | None] = mapped_column(Integer, nullable=True)
    source_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    spotify_track_id: Mapped[str | None] = mapped_column(String, nullable=True)
    source_type: Mapped[str] = mapped_column(String(40), default='curated', nullable=False)
    status: Mapped[str] = mapped_column(String(20), default='ready', nullable=False)
    checksum: Mapped[str | None] = mapped_column(String, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    persona: Mapped[Persona] = relationship(back_populates='reference_tracks')
    feature_vector: Mapped['ReferenceFeatures'] = relationship(back_populates='reference_track', uselist=False)


class ReferenceFeatures(Base):
    __tablename__ = 'reference_features'

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    reference_track_id: Mapped[str] = mapped_column(String(36), ForeignKey('reference_tracks.id'), unique=True, nullable=False)
    tempo_bpm: Mapped[float | None] = mapped_column(Double, nullable=True)
    tempo_confidence: Mapped[float | None] = mapped_column(Double, nullable=True)
    key_class: Mapped[int | None] = mapped_column(Integer, nullable=True)
    mode: Mapped[str | None] = mapped_column(String(20), nullable=True)
    meter: Mapped[str | None] = mapped_column(String(20), nullable=True)
    spectral_centroid: Mapped[float | None] = mapped_column(Double, nullable=True)
    spectral_rolloff: Mapped[float | None] = mapped_column(Double, nullable=True)
    spectral_flatness: Mapped[float | None] = mapped_column(Double, nullable=True)
    zero_crossing_rate: Mapped[float | None] = mapped_column(Double, nullable=True)
    rms_energy: Mapped[float | None] = mapped_column(Double, nullable=True)
    loudness_db: Mapped[float | None] = mapped_column(Double, nullable=True)
    dynamic_range_db: Mapped[float | None] = mapped_column(Double, nullable=True)
    mfcc_1: Mapped[float | None] = mapped_column(Double, nullable=True)
    mfcc_2: Mapped[float | None] = mapped_column(Double, nullable=True)
    mfcc_3: Mapped[float | None] = mapped_column(Double, nullable=True)
    mfcc_4: Mapped[float | None] = mapped_column(Double, nullable=True)
    mfcc_5: Mapped[float | None] = mapped_column(Double, nullable=True)
    mfcc_6: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_0: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_1: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_2: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_3: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_4: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_5: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_6: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_7: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_8: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_9: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_10: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_11: Mapped[float | None] = mapped_column(Double, nullable=True)
    harmonic_entropy: Mapped[float | None] = mapped_column(Double, nullable=True)
    onset_density: Mapped[float | None] = mapped_column(Double, nullable=True)
    beat_strength_std: Mapped[float | None] = mapped_column(Double, nullable=True)
    swing_ratio: Mapped[float | None] = mapped_column(Double, nullable=True)
    syncopation_score: Mapped[float | None] = mapped_column(Double, nullable=True)
    rhythmic_complexity: Mapped[float | None] = mapped_column(Double, nullable=True)
    transient_rate: Mapped[float | None] = mapped_column(Double, nullable=True)
    sample_dustiness: Mapped[float | None] = mapped_column(Double, nullable=True)
    low_mid_warmth: Mapped[float | None] = mapped_column(Double, nullable=True)
    melodic_range: Mapped[float | None] = mapped_column(Double, nullable=True)
    repetition_score: Mapped[float | None] = mapped_column(Double, nullable=True)
    arrangement_density: Mapped[float | None] = mapped_column(Double, nullable=True)
    feature_version: Mapped[str] = mapped_column(String(40), nullable=False)
    extracted_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)

    reference_track: Mapped[ReferenceTrack] = relationship(back_populates='feature_vector')


class UploadSession(Base):
    __tablename__ = 'upload_sessions'

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    user_id: Mapped[str | None] = mapped_column(String(36), nullable=True)
    status: Mapped[str] = mapped_column(String(20), default='queued', nullable=False)
    original_filename: Mapped[str | None] = mapped_column(String, nullable=True)
    mime_type: Mapped[str | None] = mapped_column(String(50), nullable=True)
    temp_path: Mapped[str | None] = mapped_column(String, nullable=True)
    file_size_bytes: Mapped[int | None] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    feature_vector: Mapped['UploadFeatures'] = relationship(back_populates='upload_session', uselist=False)
    comparison_runs: Mapped[list['ComparisonRun']] = relationship(back_populates='upload_session')


class UploadFeatures(Base):
    __tablename__ = 'upload_features'

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    upload_session_id: Mapped[str] = mapped_column(String(36), ForeignKey('upload_sessions.id'), unique=True, nullable=False)
    tempo_bpm: Mapped[float | None] = mapped_column(Double, nullable=True)
    tempo_confidence: Mapped[float | None] = mapped_column(Double, nullable=True)
    key_class: Mapped[int | None] = mapped_column(Integer, nullable=True)
    mode: Mapped[str | None] = mapped_column(String(20), nullable=True)
    meter: Mapped[str | None] = mapped_column(String(20), nullable=True)
    spectral_centroid: Mapped[float | None] = mapped_column(Double, nullable=True)
    spectral_rolloff: Mapped[float | None] = mapped_column(Double, nullable=True)
    spectral_flatness: Mapped[float | None] = mapped_column(Double, nullable=True)
    zero_crossing_rate: Mapped[float | None] = mapped_column(Double, nullable=True)
    rms_energy: Mapped[float | None] = mapped_column(Double, nullable=True)
    loudness_db: Mapped[float | None] = mapped_column(Double, nullable=True)
    dynamic_range_db: Mapped[float | None] = mapped_column(Double, nullable=True)
    mfcc_1: Mapped[float | None] = mapped_column(Double, nullable=True)
    mfcc_2: Mapped[float | None] = mapped_column(Double, nullable=True)
    mfcc_3: Mapped[float | None] = mapped_column(Double, nullable=True)
    mfcc_4: Mapped[float | None] = mapped_column(Double, nullable=True)
    mfcc_5: Mapped[float | None] = mapped_column(Double, nullable=True)
    mfcc_6: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_0: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_1: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_2: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_3: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_4: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_5: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_6: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_7: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_8: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_9: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_10: Mapped[float | None] = mapped_column(Double, nullable=True)
    chroma_11: Mapped[float | None] = mapped_column(Double, nullable=True)
    harmonic_entropy: Mapped[float | None] = mapped_column(Double, nullable=True)
    onset_density: Mapped[float | None] = mapped_column(Double, nullable=True)
    beat_strength_std: Mapped[float | None] = mapped_column(Double, nullable=True)
    swing_ratio: Mapped[float | None] = mapped_column(Double, nullable=True)
    syncopation_score: Mapped[float | None] = mapped_column(Double, nullable=True)
    rhythmic_complexity: Mapped[float | None] = mapped_column(Double, nullable=True)
    transient_rate: Mapped[float | None] = mapped_column(Double, nullable=True)
    sample_dustiness: Mapped[float | None] = mapped_column(Double, nullable=True)
    low_mid_warmth: Mapped[float | None] = mapped_column(Double, nullable=True)
    melodic_range: Mapped[float | None] = mapped_column(Double, nullable=True)
    repetition_score: Mapped[float | None] = mapped_column(Double, nullable=True)
    arrangement_density: Mapped[float | None] = mapped_column(Double, nullable=True)
    feature_version: Mapped[str] = mapped_column(String(40), nullable=False)
    extracted_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)

    upload_session: Mapped[UploadSession] = relationship(back_populates='feature_vector')


class ComparisonRun(Base):
    __tablename__ = 'comparison_runs'

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    upload_session_id: Mapped[str] = mapped_column(String(36), ForeignKey('upload_sessions.id'), nullable=False)
    persona_id: Mapped[str] = mapped_column(String(36), ForeignKey('personas.id'), nullable=False)
    status: Mapped[str] = mapped_column(String(20), default='queued', nullable=False)
    similarity_version: Mapped[str] = mapped_column(String(40), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    upload_session: Mapped[UploadSession] = relationship(back_populates='comparison_runs')
    results: Mapped[list['ComparisonResult']] = relationship(back_populates='comparison_run')


class ComparisonResult(Base):
    __tablename__ = 'comparison_results'

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    comparison_run_id: Mapped[str] = mapped_column(String(36), ForeignKey('comparison_runs.id'), nullable=False)
    reference_track_id: Mapped[str] = mapped_column(String(36), ForeignKey('reference_tracks.id'), nullable=False)
    similarity_score: Mapped[float] = mapped_column(Double, nullable=False)
    key_distance: Mapped[float | None] = mapped_column(Double, nullable=True)
    tempo_distance: Mapped[float | None] = mapped_column(Double, nullable=True)
    timbre_distance: Mapped[float | None] = mapped_column(Double, nullable=True)
    rhythm_distance: Mapped[float | None] = mapped_column(Double, nullable=True)
    tier: Mapped[str | None] = mapped_column(String(20), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)

    comparison_run: Mapped[ComparisonRun] = relationship(back_populates='results')


class FeedbackItem(Base):
    __tablename__ = 'feedback_items'

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    comparison_run_id: Mapped[str] = mapped_column(String(36), ForeignKey('comparison_runs.id'), nullable=False)
    category: Mapped[str] = mapped_column(String(40), nullable=False)
    feature: Mapped[str] = mapped_column(String(40), nullable=False)
    direction: Mapped[str] = mapped_column(String(40), nullable=False)
    magnitude: Mapped[float | None] = mapped_column(Double, nullable=True)
    confidence: Mapped[float | None] = mapped_column(Double, nullable=True)
    explanation: Mapped[str] = mapped_column(Text, nullable=False)
    suggested_change: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)
