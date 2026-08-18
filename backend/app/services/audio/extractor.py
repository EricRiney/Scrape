from typing import Any, Dict


def extract_audio_features(file_path: str) -> Dict[str, Any]:
    """Stub for feature extraction.

    In production this should decode the WAV/MP3 file and compute the
    feature vector used for comparison.
    """
    return {
        'tempo_bpm': 95.0,
        'tempo_confidence': 0.81,
        'key_class': 2,
        'mode': 'minor',
        'meter': '4/4',
        'spectral_centroid': 1764.0,
        'spectral_rolloff': 4350.1,
        'spectral_flatness': 0.42,
        'zero_crossing_rate': 0.08,
        'rms_energy': 0.51,
        'loudness_db': -12.4,
        'dynamic_range_db': 11.3,
        'mfcc_1': 0.33,
        'mfcc_2': 0.24,
        'mfcc_3': 0.19,
        'mfcc_4': 0.11,
        'mfcc_5': 0.09,
        'mfcc_6': 0.07,
        'chroma_0': 0.10,
        'chroma_1': 0.08,
        'chroma_2': 0.52,
        'chroma_3': 0.04,
        'chroma_4': 0.06,
        'chroma_5': 0.15,
        'chroma_6': 0.09,
        'chroma_7': 0.11,
        'chroma_8': 0.07,
        'chroma_9': 0.18,
        'chroma_10': 0.09,
        'chroma_11': 0.12,
        'harmonic_entropy': 0.66,
        'onset_density': 0.71,
        'beat_strength_std': 0.44,
        'swing_ratio': 0.63,
        'syncopation_score': 0.58,
        'rhythmic_complexity': 0.64,
        'transient_rate': 0.43,
        'sample_dustiness': 0.72,
        'low_mid_warmth': 0.69,
        'melodic_range': 0.56,
        'repetition_score': 0.48,
        'arrangement_density': 0.57,
        'feature_version': 'v1.0',
    }
