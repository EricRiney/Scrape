# Data Contract and Storage Policy

## Purpose

This document defines the storage contract for the Scrape music-comparison system. It formalizes the data model, database schema, processing lifecycle, and retention controls for audio analysis.

The system follows one design principle above all others:

- raw audio is never retained as a long-term data asset
- only extracted features, metadata, and comparison results are persisted

## Design principles

1. Keep the system explainable.
2. Do not persist user uploads or reference source media beyond the processing window.
3. Persist only derived, normalized data that enables matching and feedback.
4. Treat reference-corpus ingestion as a governed, auditable workflow.
5. Separate operational metadata from analytic feature vectors.

## Storage model overview

The application stores three categories of data:

- user/account operational data
- extracted feature vectors for uploaded and reference tracks
- comparison and recommendation outputs

The following categories are never stored as a persistent asset:

- raw user-uploaded WAV or MP3 files
- raw reference-corpus audio files after extraction
- original audio blobs for long-term retention

## Core entities

### 1. `artists`

| Field | Type | Notes |
| --- | --- | --- |
| id | UUID | primary key |
| name | text | canonical artist/persona name |
| slug | text | stable URL-safe identifier |
| bio | text | optional summary |
| created_at | timestamp | |
| updated_at | timestamp | |

### 2. `personas`

| Field | Type | Notes |
| --- | --- | --- |
| id | UUID | primary key |
| artist_id | UUID | FK to artists |
| name | text | e.g. "Madlib" |
| description | text | persona summary |
| active | boolean | whether the persona is currently enabled |
| created_at | timestamp | |
| updated_at | timestamp | |

### 3. `reference_tracks`

| Field | Type | Notes |
| --- | --- | --- |
| id | UUID | primary key |
| persona_id | UUID | FK to personas |
| title | text | track title |
| album | text | optional album title |
| release_year | integer | optional |
| source_url | text | legally sourced metadata link |
| spotify_track_id | text | optional, if available |
| source_type | text | e.g. spotify, curated, licensed |
| status | enum | `ready`, `processing`, `failed`, `excluded` |
| checksum | text | hash of source metadata or ingestion record |
| created_at | timestamp | |
| updated_at | timestamp | |

### 4. `reference_features`

| Field | Type | Notes |
| --- | --- | --- |
| id | UUID | primary key |
| reference_track_id | UUID | FK to reference_tracks |
| tempo_bpm | float | |
| tempo_confidence | float | |
| key_class | integer | 0-11 |
| mode | text | `major` or `minor` |
| meter | text | `4/4`, `3/4`, etc. |
| spectral_centroid | float | |
| spectral_rolloff | float | |
| spectral_flatness | float | |
| zero_crossing_rate | float | |
| rms_energy | float | |
| loudness_db | float | |
| dynamic_range_db | float | |
| mfcc_1 | float | |
| mfcc_2 | float | |
| mfcc_3 | float | |
| mfcc_4 | float | |
| mfcc_5 | float | |
| mfcc_6 | float | |
| chroma_0 | float | |
| chroma_1 | float | |
| chroma_2 | float | |
| chroma_3 | float | |
| chroma_4 | float | |
| chroma_5 | float | |
| chroma_6 | float | |
| chroma_7 | float | |
| chroma_8 | float | |
| chroma_9 | float | |
| chroma_10 | float | |
| chroma_11 | float | |
| harmonic_entropy | float | |
| onset_density | float | |
| beat_strength_std | float | |
| swing_ratio | float | |
| syncopation_score | float | |
| rhythmic_complexity | float | |
| transient_rate | float | |
| sample_dustiness | float | |
| low_mid_warmth | float | |
| melodic_range | float | |
| repetition_score | float | |
| arrangement_density | float | |
| feature_version | text | extraction pipeline version |
| extracted_at | timestamp | |

### 5. `upload_sessions`

| Field | Type | Notes |
| --- | --- | --- |
| id | UUID | primary key |
| user_id | UUID | optional user reference |
| status | enum | `queued`, `processing`, `complete`, `failed`, `deleted` |
| original_filename | text | original user-file name |
| mime_type | text | audio mime type |
| temp_path | text | processed-only temp storage path |
| file_size_bytes | bigint | |
| created_at | timestamp | |
| completed_at | timestamp | |
| deleted_at | timestamp | when temp file is removed |

### 6. `upload_features`

| Field | Type | Notes |
| --- | --- | --- |
| id | UUID | primary key |
| upload_session_id | UUID | FK to upload_sessions |
| tempo_bpm | float | |
| tempo_confidence | float | |
| key_class | integer | |
| mode | text | `major` or `minor` |
| meter | text | |
| spectral_centroid | float | |
| spectral_rolloff | float | |
| spectral_flatness | float | |
| zero_crossing_rate | float | |
| rms_energy | float | |
| loudness_db | float | |
| dynamic_range_db | float | |
| mfcc_1 | float | |
| mfcc_2 | float | |
| mfcc_3 | float | |
| mfcc_4 | float | |
| mfcc_5 | float | |
| mfcc_6 | float | |
| chroma_0 | float | |
| chroma_1 | float | |
| chroma_2 | float | |
| chroma_3 | float | |
| chroma_4 | float | |
| chroma_5 | float | |
| chroma_6 | float | |
| chroma_7 | float | |
| chroma_8 | float | |
| chroma_9 | float | |
| chroma_10 | float | |
| chroma_11 | float | |
| harmonic_entropy | float | |
| onset_density | float | |
| beat_strength_std | float | |
| swing_ratio | float | |
| syncopation_score | float | |
| rhythmic_complexity | float | |
| transient_rate | float | |
| sample_dustiness | float | |
| low_mid_warmth | float | |
| melodic_range | float | |
| repetition_score | float | |
| arrangement_density | float | |
| feature_version | text | |
| extracted_at | timestamp | |

### 7. `comparison_runs`

| Field | Type | Notes |
| --- | --- | --- |
| id | UUID | primary key |
| upload_session_id | UUID | FK to upload_sessions |
| persona_id | UUID | FK to personas |
| similarity_version | text | comparison algorithm version |
| created_at | timestamp | |
| completed_at | timestamp | |

### 8. `comparison_results`

| Field | Type | Notes |
| --- | --- | --- |
| id | UUID | primary key |
| comparison_run_id | UUID | FK to comparison_runs |
| reference_track_id | UUID | FK to reference_tracks |
| similarity_score | float | 0.0 to 1.0 |
| key_distance | float | |
| tempo_distance | float | |
| timbre_distance | float | |
| rhythm_distance | float | |
| tier | text | e.g. `tier_1`, `tier_2`, `tier_3` |
| created_at | timestamp | |

### 9. `feedback_items`

| Field | Type | Notes |
| --- | --- | --- |
| id | UUID | primary key |
| comparison_run_id | UUID | FK to comparison_runs |
| category | text | e.g. `timbre`, `rhythm`, `harmony` |
| feature | text | e.g. `brightness`, `syncopation` |
| direction | text | e.g. `too_bright` |
| magnitude | float | |
| confidence | float | |
| explanation | text | user-facing explanation |
| suggested_change | text | suggested action |
| created_at | timestamp | |

## Data lifecycle

### Upload processing lifecycle

1. User uploads WAV or MP3.
2. Backend stores the file in a temporary path with a short retention window.
3. Async worker reads the file and extracts features.
4. Feature vector is saved to `upload_features`.
5. Raw upload file is deleted immediately after successful extraction or marked for cleanup failure handling.
6. The user receives results from the comparison stage.
7. A cleanup job removes any remaining temporary files and expired records.

### Reference corpus ingestion lifecycle

1. Curated reference tracks are added to the corpus with source metadata.
2. The source files are processed, and the feature vector is extracted.
3. The extracted vector is stored in `reference_features`.
4. Raw source files are deleted immediately after extraction, unless a legal exception requires retention for audit reasons.
5. The corpus entry is marked `ready` and becomes eligible for similarity matching.

## No raw audio retention policy

### Formal policy

Scrape stores no raw audio for either user uploads or reference-corpus tracks beyond the processing window required to derive feature vectors.

### Allowed stored objects

- user metadata
- comparison results
- feedback results
- normalized feature vectors
- derived similarity scores
- track metadata

### Disallowed stored objects

- original uploaded audio files after processing
- original reference files after extraction
- audio waveforms or decoded audio blobs beyond processing runtime
- long-lived copies of uploaded media

### Retention windows

- temporary upload file: maximum TTL of 15 minutes after processing completion
- comparison result payload: retained as long as needed for user session or results persistence
- feature vectors: retained indefinitely for model and corpus comparison
- source metadata: retained as required by data governance and traceability

## Reference-corpus sourcing guidance

This section formalizes how the comparison corpus should be sourced and governed.

### Rules for source acquisition

- Use only tracks with clear legal access rights.
- Prefer openly licensed, artist-authorized, or commercially licensed corpus sources.
- Maintain a source registry that includes:
  - creator or rights holder
  - purchase or license status
  - source URL or catalog record
  - date of ingestion
  - method of acquisition
- Do not add a track to the corpus without confirming the rights basis.

### Approved source categories

1. licensed public catalog material
2. internally licensed or purchased rights-managed tracks
3. artist-authorized or user-owned content explicitly permitted for analysis
4. public domain material where applicable

### Disallowed source categories

- unlicensed copyrighted media downloaded in violation of rights
- redistributions of unauthorized audio files
- unverified or scraped archives with unclear provenance
- embargoed material without written permission

### Recordkeeping and auditability

Every reference track must have a source lineage record containing:

- creator / rights holder
- ingestion date
- source URL or public catalog reference
- license or authorization status
- feature extraction status
- exclusion reason, if excluded

This makes the corpus auditable and helps support legal review.

## Privacy and compliance notes

- The application should not retain raw user audio after analysis.
- The application should not share raw upload content with third parties.
- Feature extraction results should be treated as derived analytics, not raw media.
- The application must disclose its audio-processing pipeline in the product privacy policy.
- If the system later introduces cloud processing, the processing provider must be contractually bound to the same retention policy.

## Security and access controls

- Only authorized services should read feature vectors and comparison data.
- API endpoints should enforce authentication where needed.
- Temporary upload paths should be isolated from permanent storage.
- Logs should avoid storing raw audio content, file contents, or full binary payloads.
- Background jobs should delete any temporary files on failure or timeout.

## Minimal implementation contract

At minimum, the production system should enforce these rules:

- no raw upload file persists after successful extraction
- no source reference file persists after feature extraction
- all comparison logic operates on feature vectors and metadata only
- each reference track has an auditable rights record
- each processed user upload has a lifecycle record from queue to deletion

## Recommended operational policy

The policy should be written into both engineering documentation and product terms and should state clearly:

- the application compares music using extracted feature vectors
- raw audio is not retained
- reference corpus entries are sourced with legal review
- feature vectors are the only long-lived analytic representation of audio within the system

This gives the project a strong governance model while preserving a clean technical architecture.
