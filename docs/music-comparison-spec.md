# Music Comparison Specification

## Objective

Define the feature model, similarity strategy, and feedback logic used to compare a user-uploaded track against a curated reference corpus.

## Reference corpus model

The reference corpus is built from precomputed feature vectors for each tracked reference file. The system does not rely on one aggregate “average artist profile.” Instead, each reference track remains a separate point in the comparison space, and the ranking is performed over the full corpus.

This allows the app to say:
- the user's track is closest to a particular subset of Madlib tracks
- the strongest matches live within a certain tempo and key band
- the next-best matches diverge in timbre or groove

## Feature vector design

Each track is represented by a fixed feature vector with both global and derived values.

### Global feature list

- `tempo_bpm`: float
- `tempo_confidence`: float
- `key_class`: integer
- `mode`: enum (major, minor)
- `meter`: string
- `spectral_centroid`: float
- `spectral_rolloff`: float
- `spectral_flatness`: float
- `zero_crossing_rate`: float
- `rms_energy`: float
- `loudness_db`: float
- `dynamic_range_db`: float
- `mfcc_1`: float
- `mfcc_2`: float
- `mfcc_3`: float
- `mfcc_4`: float
- `mfcc_5`: float
- `mfcc_6`: float
- `chroma_0`: float
- `chroma_1`: float
- `chroma_2`: float
- `chroma_3`: float
- `chroma_4`: float
- `chroma_5`: float
- `chroma_6`: float
- `chroma_7`: float
- `chroma_8`: float
- `chroma_9`: float
- `chroma_10`: float
- `chroma_11`: float
- `harmonic_entropy`: float
- `onset_density`: float
- `beat_strength_std`: float
- `swing_ratio`: float
- `syncopation_score`: float
- `rhythmic_complexity`: float
- `transient_rate`: float
- `sample_dustiness`: float
- `low_mid_warmth`: float
- `melodic_range`: float
- `repetition_score`: float
- `arrangement_density`: float

### Meaning of select feature groups

#### MFCC values

MFCC values capture timbral texture and spectral envelope. They help distinguish warm, dusty, bright, grainy, or compressed sounds even when pitch and rhythm are similar.

#### Chroma values

`chroma_0..chroma_11` represent the twelve pitch classes: C, C#, D, D#, E, F, F#, G, G#, A, A#, B. These are useful for tonal center detection, mode analysis, and harmonic similarity.

## Similarity model

The system calculates similarity as a weighted normalized distance between two feature vectors. Each feature contributes based on musical importance.

### Distance formula

For each feature:
- continuous values: normalize by a feature-specific range
- key: use circular key distance, since the ordering of pitch classes is cyclic
- mode: apply a mismatch penalty for major/minor differences
- tempo: normalize BPM difference to a realistic comparison range
- categorical values: use binary mismatch penalties

Weighted similarity:

similarity = sum(weight_i * similarity_i) / sum(weight_i)

where:
- similarity_i = 1 - normalized_distance_i

### Recommended weights

- key and mode: 0.18
- tempo: 0.18
- timbre / brightness: 0.14
- rhythmic density: 0.14
- swing / syncopation: 0.12
- harmonic complexity: 0.10
- melodic range: 0.08
- sample texture: 0.06
- dynamics: 0.05
- repetition / structure: 0.05

## Candidate bucketing logic

The app should not compare the uploaded track against all reference tracks with equal weight. Instead, it should narrow and rank candidates in stages.

### Stage 1: Candidate narrowing

Assign reference tracks to buckets based on:
- key bucket
- mode bucket
- tempo bucket
- brightness bucket
- density bucket
- groove bucket
- meter bucket

Then filter the uploaded track against candidate tracks that match:
- same or near key
- same mode
- same or near tempo band
- same brightness band
- same or near density level
- same meter

### Stage 2: Weighted ranking

For the narrowed set, compute weighted similarity and sort descending.

### Stage 3: Bell-curve style tiers

Return results in groups such as:
- Tier 1: strongest match; same key, same mode, similar tempo and texture
- Tier 2: same key, slightly different tempo or texture
- Tier 3: same tempo, different key or mode
- Tier 4: same mood or timbre but different harmonic profile
- Tier 5: broader but still plausible references

This allows the app to explain not only that a track is similar, but why and where the similarity breaks down.

## Feedback taxonomy

Feedback should map to musical categories rather than raw numbers alone.

### 1. Harmonic palette

- key mismatch
- mode mismatch
- harmonic complexity mismatch
- melodic tension mismatch

### 2. Rhythmic drive

- tempo mismatch
- swing mismatch
- syncopation mismatch
- rhythmic density mismatch

### 3. Timbre and texture

- too bright / too dark
- too clean / too dusty
- too compressed / too loose
- weak low-end / excessive low-end

### 4. Production character

- sample grain too polished or too harsh
- too much stereo width or not enough depth
- dynamic range mismatch
- transients too sharp or too soft

### 5. Sample treatment

- not enough slice and chop
- too much clean sample clarity
- too little degradation or texture
- too much layering or too little layering

### 6. Arrangement and structure

- repetition mismatch
- section contrast mismatch
- arrangement density mismatch
- dynamic contour mismatch

### 7. Melodic contour

- melodic range mismatch
- phrase length mismatch
- melodic complexity mismatch
- contour too static or too angular

### 8. Groove and phrasing

- off-beat emphasis missing
- not enough humanization
- too mechanical
- too rigid or too loose

## Feedback structure

Each feedback item should contain:

- `category`: string
- `feature`: string
- `direction`: enum (`too_high`, `too_low`, `too_fast`, `too_slow`, `too_bright`, etc.)
- `magnitude`: float
- `confidence`: float
- `explanation`: string
- `suggested_change`: string

Example:

- category: `timbre`
- feature: `brightness`
- direction: `too_bright`
- magnitude: `0.18`
- confidence: `0.82`
- explanation: `Your upload is brighter than the closest Madlib matches in this tempo and key band.`
- suggested_change: `Reduce top-end energy and increase low-mid warmth with darker sample selection or gentle filtering.`

## No raw audio retention policy

Raw audio should never be stored for long-term analysis.

The practical policy is:
- user uploads are processed in temporary storage
- feature vectors are extracted immediately
- the raw upload is deleted after processing
- reference audio is not retained if the feature vectors are already available
- only extracted feature values, metadata, and comparison outputs are stored

## Legal and compliance notes

- Source only legally acquired reference material.
- Prefer a documented, auditable corpus source policy.
- Store feature vectors instead of raw audio whenever possible.
- Avoid redistributing reference media files.
- Add a clear data handling policy for uploads and processing.
- Treat this system as an audio-processing workflow with privacy and copyright responsibilities.

## Success criteria

The system succeeds when it can:
- accept a user audio track
- extract a stable feature vector
- compare the track against a reference corpus
- rank the closest reference tracks in a meaningful way
- explain where the uploaded track differs from the closest matches
- surface actionable advice without storing raw audio
