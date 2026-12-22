import problemsJson from "@/data/problems.json";
import theoryQuestionsJson from "@/data/theory-questions.json";

export interface ProblemRecord {
  id: string;
  slug: string;
  competition: string;
  year: number;
  stage: string;
  title: string;
  domain: string;
  difficulty: string;
  evaluationMetric: string | null;
  tags: string;
  description: string;
  editorial: string | null;
  starterCode: string | null;
  datasetUrl: string | null;
  officialPdfUrl: string | null;
}

export interface TheoryQuestionRecord {
  id: string;
  slug: string;
  competition: string;
  year: number;
  stage: string;
  topic: string;
  difficulty: string;
  question: string;
  options: string;
  correctAnswer: string;
  explanation: string;
  tags: string;
}

const problems = problemsJson as ProblemRecord[];
const theoryQuestions = theoryQuestionsJson as TheoryQuestionRecord[];

function compareByYearDescCompetitionAsc(
  a: { year: number; competition: string },
  b: { year: number; competition: string }
): number {
  if (b.year !== a.year) return b.year - a.year;
  return a.competition.localeCompare(b.competition);
}

export function getAllProblems(): ProblemRecord[] {
  return [...problems].sort(compareByYearDescCompetitionAsc);
}

export function getFeaturedProblems(limit = 6): ProblemRecord[] {
  return [...problems]
    .sort((a, b) => b.year - a.year)
    .slice(0, limit);
}

export function getProblems(filters?: {
  competition?: string;
  domain?: string;
  difficulty?: string;
  q?: string;
}): ProblemRecord[] {
  const competition = filters?.competition || "all";
  const domain = filters?.domain || "all";
  const difficulty = filters?.difficulty || "all";
  const query = (filters?.q || "").trim().toLowerCase();

  return problems
    .filter((problem) => {
      if (competition !== "all" && problem.competition !== competition) {
        return false;
      }
      if (domain !== "all" && problem.domain !== domain) {
        return false;
      }
      if (difficulty !== "all" && problem.difficulty !== difficulty) {
        return false;
      }
      if (query) {
        const matchesTitle = problem.title.toLowerCase().includes(query);
        const matchesTags = problem.tags.toLowerCase().includes(query);
        const matchesSlug = problem.slug.toLowerCase().includes(query);
        if (!matchesTitle && !matchesTags && !matchesSlug) {
          return false;
        }
      }
      return true;
    })
    .sort(compareByYearDescCompetitionAsc);
}

export function getProblemBySlug(slug: string): ProblemRecord | null {
  return problems.find((p) => p.slug === slug) ?? null;
}

export function getAllProblemSlugs(): string[] {
  return problems.map((p) => p.slug);
}

export function getTotalProblemsCount(): number {
  return problems.length;
}

export function getAllTheoryQuestions(): TheoryQuestionRecord[] {
  return [...theoryQuestions].sort(compareByYearDescCompetitionAsc);
}

export function getTotalTheoryQuestionsCount(): number {
  return theoryQuestions.length;
}

export function getCompetitionGroups(): Array<{ competition: string; count: number }> {
  const counts = new Map<string, number>();
  for (const problem of problems) {
    counts.set(problem.competition, (counts.get(problem.competition) ?? 0) + 1);
  }
  return Array.from(counts.entries())
    .map(([competition, count]) => ({ competition, count }))
    .sort((a, b) => a.competition.localeCompare(b.competition));
}
