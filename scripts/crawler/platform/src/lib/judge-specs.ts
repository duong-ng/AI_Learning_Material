import judgeSpecsJson from "@/data/judge-specs.json";
import type { JudgeSpec } from "./judge-types";

const specs = judgeSpecsJson as Record<string, JudgeSpec>;

export function getJudgeSpecBySlug(slug: string): JudgeSpec | null {
  return specs[slug] ?? null;
}

export function getAllJudgeSpecs(): Record<string, JudgeSpec> {
  return specs;
}

export function getJudgeProblemCount(): number {
  return Object.keys(specs).length;
}
