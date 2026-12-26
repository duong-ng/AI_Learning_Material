import * as fs from "fs";
import * as path from "path";
import { getAllJudgeSpecs } from "../src/lib/judge-specs";
import { evaluateSubmission } from "../src/lib/judge-engine";

function main() {
  const specs = getAllJudgeSpecs();
  const slugs = Object.keys(specs).sort();
  const benchRoot = path.resolve(__dirname, "../public/benchmarks");
  const failures: string[] = [];

  for (const slug of slugs) {
    const spec = specs[slug];
    const samplePath = path.join(benchRoot, slug, spec.sampleFilename);
    if (!fs.existsSync(samplePath)) {
      failures.push(`${slug}: missing sample file ${samplePath}`);
      continue;
    }
    const sampleRaw = fs.readFileSync(samplePath, "utf-8");
    const res = evaluateSubmission(slug, sampleRaw, spec.sampleFilename);
    const badRes = evaluateSubmission(slug, "totally_invalid,col\nx,y\n", "bad.csv");

    if (!res.ok || res.verdict === "FORMAT_ERROR") {
      failures.push(`${slug}: sample returned ${res.verdict} (${res.message})`);
      continue;
    }
    const diff = Math.abs(res.score - spec.baselineScore);
    if (diff > 0.1) {
      failures.push(
        `${slug}: TS baseline ${res.score} != Python baseline ${spec.baselineScore} (diff=${diff.toFixed(4)})`
      );
      continue;
    }
    if (badRes.verdict !== "FORMAT_ERROR") {
      failures.push(`${slug}: malformed input returned ${badRes.verdict} instead of FORMAT_ERROR`);
    }
  }

  if (failures.length > 0) {
    console.error("JUDGE PARITY TEST FAILURES:");
    for (const f of failures) console.error("  -", f);
    process.exit(1);
  }
  console.log(
    `TS JUDGE PARITY TEST PASSED: ${slugs.length}/${slugs.length} practical problems matched Python baseline scores within 0.1 and rejected malformed inputs!`
  );
}

main();
