# Architecture

## Overview

Scrape is a music-analysis application concept that compares user-uploaded audio to a precomputed reference corpus and returns feedback about how to move closer to a chosen musical persona or artist reference set.

The current design focuses on a Madlib-inspired comparison workflow: rank the closest reference tracks from the corpus, explain the strongest similarities and mismatches, and translate those comparisons into actionable feedback.

## Goals

- compare a single uploaded track against a curated reference corpus
- prioritize closest reference matches rather than one averaged artist archetype
- surface explainable, musically grounded feedback
- keep the system extensible for additional personas and future ML-powered analysis
- avoid retaining raw audio files

## Core architecture

### 1. Upload and ingestion layer

- Accept a WAV or MP3 upload from the client
- Validate file type, size, and format
- Store the file temporarily for processing only
- Move the file into an async processing job

### 2. Feature extraction layer

- Extract a fixed feature vector from the uploaded track
- Use a stable, versioned feature extraction pipeline
- Persist only the derived feature values, not the original waveform or file bytes
- Normalize values according to configuration for comparison

### 3. Reference corpus layer

- Maintain a curated corpus of reference tracks
- Precompute each track's feature vector once and persist the vectors in a structured database
- Group tracks by artist persona and similarity clusters
- Rank tracks dynamically against the uploaded file

### 4. Comparison engine

- Compare the uploaded track's feature vector against each reference feature vector
- Apply weighted feature distances with domain-specific weighting
- Score and rank tracks from strongest to weakest match
- Partition results into similarity tiers or bands

### 5. Feedback generation layer

- Translate the top differences into musical feedback categories
- Explain mismatch in terms such as tempo, key, brightness, density, groove, timbre, and harmonic complexity
- Offer concrete suggestions for how to adjust the mix, arrangement, or performance toward the target style

### 6. API and web layer

- Provide a small set of API endpoints for uploading tracks, triggering analysis, and retrieving results
- Show ranked results and explainers in a browser-based UI
- Allow persona selection such as "Madlib"

## Technology direction

### Backend

- Python with FastAPI
- PostgreSQL for structured metadata and feature vectors
- Redis for caching and worker coordination
- Celery for asynchronous analysis jobs
- Librosa and/or Essentia for audio feature extraction
- Spotipy or metadata APIs for supplemental artist and track enrichment

### Frontend

- React with TypeScript
- Upload workflow with progress state
- Ranked comparison cards and detail panels
- Visualizations for waveform, key/tempo markers, and feature comparisons

## Data flow

1. User uploads WAV or MP3.
2. Backend validates the file and creates a processing job.
3. Feature extraction computes a fixed vector for the uploaded track.
4. The comparison engine loads the reference corpus feature vectors.
5. The system scores and ranks comparable tracks by weighted similarity.
6. The app groups results into similarity tiers.
7. The feedback layer explains the strongest mismatches and suggests next steps.
8. The temporary upload is deleted after extraction.

## No raw audio retention policy

Scrape does not retain raw reference audio or user-uploaded audio. The system stores only extracted summary data required for comparison purposes:

- feature vectors
- metadata such as BPM, key, artist, and track title
- similarity scores and comparison results
- derived recommendation payloads

This limits retention, protects privacy, and keeps the system focused on analysis rather than media storage.

## Legal and compliance notes

- Use only legally acquired source material for the reference corpus.
- Compute and store feature vectors instead of redistributing raw audio tracks.
- Keep the corpus sourcing policy explicit and auditable.
- Avoid retaining raw uploads or source files after extraction.
- Treat audio analysis as a data-processing workflow with careful privacy and copyright awareness.

## Future extensibility

This project is designed to support a staged roadmap:

- Phase 1: curated, precomputed feature corpus and rule-based feedback
- Phase 2: richer feedback taxonomy and persona-specific tuning
- Phase 3: ML-based similarity and clustering
- Phase 4: expanded reference personas and larger corpus sizes

The architecture intentionally supports this growth without changing the core comparison model.
