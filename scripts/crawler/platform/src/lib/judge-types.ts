export type JudgeVerdict = "ACCEPTED" | "PARTIAL" | "BASELINE" | "FORMAT_ERROR";

export interface JudgeSpec {
  slug: string;
  family: string;
  mode?: string;
  metricName: string;
  direction: "higher" | "lower";
  formulaLatex: string;
  submissionFormat: "csv" | "json" | "jsonl";
  acceptedExtensions: string[];
  requiredColumns: string[];
  schemaDescription: string;
  notes?: string;
  sourceNote: string;
  testCount: number;
  baselineScore: number;
  targetScore: number;
  testInputPath: string;
  sampleSubmissionPath: string;
  testFilename: string;
  sampleFilename: string;
  samplePreview: string;
}

export interface JudgeSubMetric {
  label: string;
  value: string;
  hint?: string;
}

export interface JudgeValidation {
  rowsSubmitted: number;
  rowsExpected: number;
  missingIds: string[];
  extraIds: string[];
  invalidEntries: string[];
}

export interface JudgeResult {
  ok: boolean;
  slug: string;
  filename?: string;
  verdict: JudgeVerdict;
  score: number; // 0..100 normalized
  rawMetricName: string;
  rawMetricValue: number;
  baselineScore: number;
  deltaVsBaseline: number;
  message: string;
  subMetrics: JudgeSubMetric[];
  validation: JudgeValidation;
  evaluatedAt: string;
}
