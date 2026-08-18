export type Persona = {
  id: string;
  name: string;
  description?: string;
  active?: boolean;
};

export type UploadStatus = 'queued' | 'processing' | 'complete' | 'failed' | 'deleted';

export type ComparisonResult = {
  reference_track_id: string;
  title: string;
  similarity_score: number;
  tier: string;
  key_distance?: number;
  tempo_distance?: number;
  timbre_distance?: number;
};

export type FeedbackItem = {
  category: string;
  feature: string;
  direction: string;
  magnitude?: number;
  confidence?: number;
  explanation: string;
  suggested_change: string;
};
