"use client";

import React from "react";
import ReactMarkdown from "react-markdown";
import remarkMath from "remark-math";
import remarkGfm from "remark-gfm";
import rehypeKatex from "rehype-katex";
import "katex/dist/katex.min.css";
import { CodeViewer } from "./code-viewer";
import { MermaidViewer } from "./mermaid-viewer";
import { SvgViewer } from "./svg-viewer";
import { Sparkles, Image as ImageIcon } from "lucide-react";

interface MarkdownMathProps {
  content: string;
  className?: string;
}

function isInsideMath(textBefore: string): boolean {
  const clean = textBefore.replace(/\\\$/g, "");
  const doubleDollars = (clean.match(/\$\$/g) || []).length;
  if (doubleDollars % 2 !== 0) return true;
  const withoutDouble = clean.replace(/\$\$/g, "");
  const singleDollars = (withoutDouble.match(/\$/g) || []).length;
  if (singleDollars % 2 !== 0) return true;
  return false;
}

// Unicode placeholder for pipe chars inside LaTeX math — chosen to be extremely unlikely in real content
const MATH_PIPE_PLACEHOLDER = "\u2502"; // BOX DRAWINGS LIGHT VERTICAL (│)

/**
 * Protect pipe characters inside LaTeX math so GFM table parsing won't treat them as column delimiters.
 * Works for both inline ($...$) and display ($$...$$) math, and also protects \| norm notation.
 */
function protectMathPipes(text: string): string {
  // Protect $$ ... $$ first (display math)
  let result = text.replace(/\$\$([\s\S]*?)\$\$/g, (match, inner) => {
    return "$$" + inner.replace(/\|/g, MATH_PIPE_PLACEHOLDER) + "$$";
  });
  // Protect $ ... $ (inline math) — non-greedy, single-line
  result = result.replace(/\$([^\n$]+?)\$/g, (match, inner) => {
    return "$" + inner.replace(/\|/g, MATH_PIPE_PLACEHOLDER) + "$";
  });
  // Protect \| norm notation outside math delimiters (e.g., \|x\| or \|A\|_F)
  result = result.replace(/\\\|/g, "\\" + MATH_PIPE_PLACEHOLDER);
  return result;
}

/**
 * Restore protected pipe placeholders.
 * - Inside GFM table rows: emit \vert / \Vert so the GFM parser never sees a raw `|` inside a cell
 *   (a raw pipe in `$P(A | B)$` would otherwise split the cell into two columns).
 * - Elsewhere: restore the original `|`.
 */
function restoreMathPipes(text: string): string {
  const ph = MATH_PIPE_PLACEHOLDER;
  return text
    .split("\n")
    .map((line) => {
      if (!line.includes(ph)) return line;
      if (isTableLine(line)) {
        // Trailing space prevents merging with the next letter (e.g. `\vertB` would be an unknown command)
        return line.split("\\" + ph).join("\\Vert ").split(ph).join("\\vert ");
      }
      return line.split(ph).join("|");
    })
    .join("\n");
}

/**
 * remark-math only treats `$$` as a display block when the fence sits on its own line.
 * Content written right after the opening `$$` (e.g. `$$\begin{bmatrix}`) is parsed as fence
 * metadata and silently dropped, which breaks KaTeX. Move glued multi-line fences onto their own lines.
 */
function normalizeDisplayMathFences(text: string): string {
  return text.replace(/\$\$([\s\S]*?)\$\$/g, (match, inner: string) => {
    if (!inner.includes("\n")) return match; // single-line $$...$$ is fine
    return `\n\n$$\n${inner.trim()}\n$$\n\n`;
  });
}

/**
 * Detect if a line is part of a GFM table (starts and ends with |, or is a delimiter row like |:---|)
 */
function isTableLine(line: string): boolean {
  const trimmed = line.trim();
  // Must start and end with | and have at least one | in between (for columns)
  if (!/^\|.*\|$/.test(trimmed)) return false;
  // Exclude lines that are just a single pipe or empty pipes
  const pipeCount = (trimmed.match(/\|/g) || []).length;
  return pipeCount >= 3; // At least 2 columns = 3 pipes
}

/**
 * Check if a line is a GFM table delimiter row (contains :--- or ---: or :---:)
 */
function isTableDelimiterLine(line: string): boolean {
  const trimmed = line.trim();
  return /^\|[\s:|-]*\|$/.test(trimmed) && /:?-{3,}:?/.test(trimmed);
}

function preprocessMarkdownContent(text: string): string {
  if (!text) return "";
  let processed = text;

  // 1. Normalize LaTeX delimiters
  // Normalize \[ ... \] to $$ ... $$
  processed = processed.replace(/\\\[([\s\S]*?)\\\]/g, (_, eq) => `\n$$\n${eq.trim()}\n$$\n`);
  // Normalize \( ... \) to $ ... $
  processed = processed.replace(/\\\(([\s\S]*?)\\\)/g, (_, eq) => `$${eq.trim()}$`);

  // 2. Wrap naked LaTeX matrices (\begin{bmatrix}, \begin{pmatrix}, \begin{array}, etc.) if not already inside $$ or $
  processed = processed.replace(
    /\\begin\{(?:bmatrix|pmatrix|vmatrix|Vmatrix|matrix|array)\}[\s\S]*?\\end\{(?:bmatrix|pmatrix|vmatrix|Vmatrix|matrix|array)\}/g,
    (mat, offset, fullStr) => {
      const textBefore = fullStr.slice(0, offset);
      if (isInsideMath(textBefore)) {
        return mat;
      }
      return `\n\n$$\n${mat.trim()}\n$$\n\n`;
    }
  );

  // 2b. Put multi-line $$ fences on their own lines (fixes `$$\begin{bmatrix}` rendering as "undefined")
  processed = normalizeDisplayMathFences(processed);

  // 3. Fix multiple-choice options formatting
  // Handles both inline/crammed options and pre-bulleted options without creating empty <li> bullets
  const hasBulletedOptions = /(?:^|\n)\s*[-*•]\s*\**[A-D][.)]\**/i.test(processed);

  if (!hasBulletedOptions && /\b[A]\.\s+[\s\S]*?\b[B]\.\s+[\s\S]*?\b[C]\.\s+[\s\S]*?\b[D]\.\s+/i.test(processed)) {
    // Format label header
    processed = processed.replace(/(Các phương án(?: lựa chọn)?:\s*)/gi, (m) => `\n\n**${m.trim()}**\n\n`);
    // Ensure A. starts on its own bullet line
    processed = processed.replace(/(?:^|\n)\s*\b([A])\.\s+/g, "\n\n- **A.** ");
    processed = processed.replace(/([^\n])\s*\b([A])\.\s+/g, "$1\n\n- **A.** ");
    // Ensure B, C, D are separated into bullet lines
    processed = processed.replace(/\s+\b([B-D])\.\s+/g, (_, p1) => `\n- **${p1.toUpperCase()}.** `);
  } else if (hasBulletedOptions) {
    // Normalize bullet prefixes cleanly to "- **A.** " without creating extra bullets
    processed = processed.replace(/(?:^|\n)\s*[-*•]\s*\**([A-D])[.)]\**\s*/gi, (_, opt) => `\n- **${opt.toUpperCase()}.** `);
  }

  // 4. TABLE & CONFUSION MATRIX REPAIRS:
  // STEP A: Protect pipe characters inside LaTeX math BEFORE any table manipulation
  processed = protectMathPipes(processed);

  // STEP B: Split glued table rows ONLY for non-table contexts.
  // A "glued row" is when two table rows are on the same line with || between them
  // but we must NOT split valid table column separators like "| value1 | value2 |"
  // Strategy: only split || that is NOT within a well-formed table row
  const lines = processed.split("\n");
  const fixedLines: string[] = [];
  for (const line of lines) {
    if (isTableLine(line)) {
      // Well-formed table line — leave it untouched
      fixedLines.push(line);
    } else {
      // Not a table line: check if it has glued table rows (e.g. "| A | B || C | D |")
      // This means two complete table rows were joined on one line
      const gluedMatch = line.match(/^(\s*\|.+?\|)\s*(\|.+?\|)$/);
      if (gluedMatch) {
        fixedLines.push(gluedMatch[1]);
        fixedLines.push(gluedMatch[2]);
      } else {
        fixedLines.push(line);
      }
    }
  }
  processed = fixedLines.join("\n");

  // STEP C: Ensure tables have a delimiter row right after the header.
  // Only the FIRST row of a table block is a header — never insert delimiters between data rows.
  const linesAfterSplit = processed.split("\n");
  const fixedLines2: string[] = [];
  let i = 0;
  while (i < linesAfterSplit.length) {
    const line = linesAfterSplit[i];
    fixedLines2.push(line);
    const prevLine = i > 0 ? linesAfterSplit[i - 1] : "";
    const isFirstRowOfBlock = isTableLine(line) && !isTableLine(prevLine);
    if (isFirstRowOfBlock && !isTableDelimiterLine(line)) {
      const nextLine = linesAfterSplit[i + 1];
      if (nextLine && isTableLine(nextLine) && !isTableDelimiterLine(nextLine)) {
        // Header followed directly by a data row — insert the missing delimiter row
        const cols = (line.trim().match(/\|/g) || []).length - 1;
        fixedLines2.push("|" + " :--- |".repeat(cols));
      }
    }
    i++;
  }
  processed = fixedLines2.join("\n");

  // STEP D: Collapse any blank lines inside table blocks
  // GFM strictly requires no blank lines between header row and delimiter (|:---|:---:|), or between rows!
  let prev = "";
  while (prev !== processed) {
    prev = processed;
    processed = processed.replace(/((?:^|\n)\s*\|[^\n]+?\|)\s*\n\s*\n\s*(\|[^\n]+?\|(?:\n|$))/g, "$1\n$2");
  }

  // STEP E: Ensure table has an empty line before it if preceded by normal text
  processed = processed.replace(/([^\n|])\n(\s*\|[^\n]+?\|\n\s*\|[\s: -]+\|)/g, "$1\n\n$2");

  // STEP F: Restore protected pipes (as \vert inside table rows, as | elsewhere)
  processed = restoreMathPipes(processed);

  // 5. Normalize HTML <a> and <img> tags to Markdown
  // 5a. Convert <a href="..."><img ... /></a> before standalone <img> so linked badges (e.g. Open In Colab) work cleanly
  processed = processed.replace(
    /<a\s+[^>]*href=["']([^"']+)["'][^>]*>\s*<img\s+[^>]*src=["']([^"']+)["'][^>]*alt=["']([^"']*)["'][^>]*\/?>\s*<\/a>/gi,
    "[![$3]($2)]($1)"
  );
  processed = processed.replace(
    /<a\s+[^>]*href=["']([^"']+)["'][^>]*>\s*<img\s+[^>]*alt=["']([^"']*)["'][^>]*src=["']([^"']+)["'][^>]*\/?>\s*<\/a>/gi,
    "[![$2]($3)]($1)"
  );
  processed = processed.replace(
    /<a\s+[^>]*href=["']([^"']+)["'][^>]*>\s*<img\s+[^>]*src=["']([^"']+)["'][^>]*\/?>\s*<\/a>/gi,
    "[![Open Link]($2)]($1)"
  );
  // 5b. Convert simple HTML text links <a href="...">text</a> to [text](url)
  processed = processed.replace(
    /<a\s+[^>]*href=["']([^"']+)["'][^>]*>([^<]+)<\/a>/gi,
    "[$2]($1)"
  );
  // 5c. Strip wrapper <p align="..."> and </p> tags so they don't render as literal text
  processed = processed.replace(/<\/?p(?:\s+align=["'][^"']*["'])?\s*>/gi, "\n\n");
  // 5d. Normalize standalone HTML <img> tags to Markdown images
  processed = processed.replace(/<img\s+[^>]*src=["']([^"']+)["'][^>]*alt=["']([^"']*)["'][^>]*\/?>/gi, "![$2]($1)");
  processed = processed.replace(/<img\s+[^>]*alt=["']([^"']*)["'][^>]*src=["']([^"']+)["'][^>]*\/?>/gi, "![$1]($2)");
  processed = processed.replace(/<img\s+[^>]*src=["']([^"']+)["'][^>]*\/?>/gi, "![Hình ảnh minh họa]($1)");

  // 6. Clean up KaTeX red undefined or standalone undefined placeholders from models
  processed = processed.replace(/(?:\$\$|\$)?\\(?:text)?color\{red\}\{(?:undefined|chưa xác định)\}(?:\$\$|\$)?/gi, "\n\n> ℹ️ *[Mô hình không tạo file ảnh tĩnh — Vui lòng xem cấu trúc ma trận KaTeX & sơ đồ trực quan bên dưới]*\n\n");
  processed = processed.replace(/(?:\$\$|\$)?\\undefined(?:\$\$|\$)?/gi, "");

  // 7. Wrap standalone SVG tags into ```svg code blocks
  processed = processed.replace(/(?:^|\n)(<svg[\s\S]*?<\/svg>)(?:\n|$)/gi, "\n\n```svg\n$1\n```\n\n");

  // 8. Wrap naked LaTeX formulas if whole string is LaTeX formula
  const trimmed = processed.trim();
  if (!trimmed.includes("$") && !trimmed.includes("```")) {
    if (
      trimmed.startsWith("\\") ||
      /\\(sqrt|sum|prod|frac|alpha|beta|gamma|delta|epsilon|sigma|theta|lambda|mu|pi|rho|tau|omega|nabla|int|mathbf|mathbb|mathcal|le|ge|times)/.test(trimmed) ||
      /^[A-Za-z]\^\*\(.+?\)\s*=/.test(trimmed) || // e.g. Q^*(s, a) = ...
      /^[A-Za-z]_[A-Za-z0-9]+\s*=/.test(trimmed) // e.g. d_k = ...
    ) {
      processed = `$${trimmed}$`;
    }
  }

  return processed;
}

export function MarkdownMath({ content, className = "" }: MarkdownMathProps) {
  if (!content) return null;
  const sanitizedContent = preprocessMarkdownContent(content);

  return (
    <div className={`prose prose-slate dark:prose-invert max-w-none leading-relaxed break-words ${className}`}>
      <ReactMarkdown
        remarkPlugins={[remarkMath, remarkGfm]}
        rehypePlugins={[rehypeKatex]}
        components={{
          code({ className, children, ...props }) {
            const match = /language-(\w+)/.exec(className || "");
            const isInline = !match && !String(children).includes("\n");

            if (isInline) {
              return (
                <code
                  className="rounded bg-muted/80 px-1.5 py-0.5 font-mono text-xs font-semibold text-primary border border-border/40"
                  {...props}
                >
                  {children}
                </code>
              );
            }

            const language = (match ? match[1] : "python").toLowerCase();
            const codeString = String(children).replace(/\n$/, "");

            if (language === "mermaid") {
              return <MermaidViewer chart={codeString} />;
            }

            if (language === "svg" || ((language === "html" || language === "xml") && codeString.trim().startsWith("<svg"))) {
              return <SvgViewer svgContent={codeString} />;
            }

            return (
              <div className="my-4 not-prose">
                <CodeViewer code={codeString} language={language} />
              </div>
            );
          },
          a({ href, children, ...props }) {
            const hrefStr = typeof href === "string" ? href : "";
            const isExternal = /^https?:\/\//i.test(hrefStr);
            return (
              <a
                href={hrefStr}
                target={isExternal ? "_blank" : undefined}
                rel={isExternal ? "noopener noreferrer" : undefined}
                className="text-indigo-400 hover:text-indigo-300 underline underline-offset-2 transition-colors"
                {...props}
              >
                {children}
              </a>
            );
          },
          img({ src, alt, ...props }) {
            const srcStr = typeof src === "string" ? src : "";
            const isBadge =
              srcStr.includes("colab-badge.svg") ||
              srcStr.includes("shields.io") ||
              srcStr.includes("badge.svg") ||
              /open in colab/i.test(alt || "");

            if (isBadge) {
              return (
                <img
                  src={src}
                  alt={alt || "Badge"}
                  className="inline-block h-7 w-auto my-1 rounded hover:opacity-90 transition-opacity not-prose"
                  loading="lazy"
                  {...props}
                />
              );
            }

            const isInvalidSrc =
              !srcStr ||
              srcStr === "undefined" ||
              srcStr.includes("undefined") ||
              srcStr === "null" ||
              srcStr.startsWith("attachment:") ||
              srcStr.startsWith("image.png") ||
              srcStr.startsWith("image.jpg");

            if (isInvalidSrc) {
              return (
                <div className="my-4 rounded-xl border border-dashed border-indigo-500/40 bg-indigo-950/20 p-4 text-center not-prose">
                  <div className="flex items-center justify-center gap-2 text-indigo-300 font-semibold text-xs mb-1">
                    <Sparkles className="w-4 h-4 text-indigo-400" />
                    <span>Minh họa trực quan: {alt || "Mô hình / Sơ đồ khái niệm"}</span>
                  </div>
                  <p className="text-[11px] text-muted-foreground italic">
                    (Vui lòng xem chi tiết qua khối ma trận số KaTeX hoặc bảng so sánh bên dưới)
                  </p>
                </div>
              );
            }

            return (
              <figure className="my-5 rounded-2xl overflow-hidden border border-border/80 bg-card/60 backdrop-blur-sm shadow-xl not-prose">
                <div className="p-3 bg-muted/30 flex items-center justify-center">
                  <img
                    src={src}
                    alt={alt || "Minh họa kiến thức AI"}
                    className="max-h-[500px] w-auto max-w-full rounded-xl object-contain mx-auto shadow-md bg-white/95 p-2"
                    loading="lazy"
                    onError={(e) => {
                      const target = e.currentTarget;
                      target.style.display = "none";
                      const parent = target.parentElement;
                      if (parent) {
                        const fallbackDiv = document.createElement("div");
                        fallbackDiv.className = "p-4 text-center text-xs text-muted-foreground";
                        fallbackDiv.innerText = `📷 [Hình ảnh: ${alt || src}]`;
                        parent.appendChild(fallbackDiv);
                      }
                    }}
                    {...props}
                  />
                </div>
                {alt && (
                  <figcaption className="text-center text-xs text-slate-300 font-medium py-2 px-4 border-t border-border/40 bg-background/50">
                    📷 {alt}
                  </figcaption>
                )}
              </figure>
            );
          },
          h1({ children }) {
            return <h1 className="text-2xl font-black tracking-tight text-foreground border-b border-border pb-2 mt-6 mb-4">{children}</h1>;
          },
          h2({ children }) {
            return <h2 className="text-xl font-bold tracking-tight text-foreground border-b border-border/50 pb-1.5 mt-6 mb-3">{children}</h2>;
          },
          h3({ children }) {
            return <h3 className="text-lg font-bold text-foreground mt-5 mb-2 text-indigo-400">{children}</h3>;
          },
          p({ children }) {
            return <p className="mb-3 text-slate-300 leading-relaxed">{children}</p>;
          },
          ul({ children }) {
            return <ul className="list-disc pl-6 mb-4 space-y-1.5 text-slate-300">{children}</ul>;
          },
          ol({ children }) {
            return <ol className="list-decimal pl-6 mb-4 space-y-1.5 text-slate-300">{children}</ol>;
          },
          blockquote({ children }) {
            return (
              <blockquote className="border-l-4 border-indigo-500 bg-indigo-950/20 pl-4 py-2 italic text-slate-300 rounded-r my-4">
                {children}
              </blockquote>
            );
          },
          table({ children, ...props }) {
            return (
              <div className="overflow-x-auto my-5 rounded-xl border border-border/80 bg-card/60 backdrop-blur-sm shadow-lg">
                <table className="w-full text-sm border-collapse" {...props}>{children}</table>
              </div>
            );
          },
          thead({ children, ...props }) {
            return <thead className="bg-muted/80 text-foreground font-bold border-b border-border/80" {...props}>{children}</thead>;
          },
          th({ children, style, ...props }) {
            return (
              <th
                style={style}
                className="px-4 py-3 font-bold text-xs uppercase tracking-wider text-indigo-300 border-r border-border/40 last:border-r-0 whitespace-nowrap"
                {...props}
              >
                {children}
              </th>
            );
          },
          td({ children, style, ...props }) {
            return (
              <td
                style={style}
                className="px-4 py-2.5 border-b border-border/40 border-r border-border/40 last:border-r-0 text-slate-300 align-middle leading-relaxed"
                {...props}
              >
                {children}
              </td>
            );
          },
          tr({ children, ...props }) {
            return <tr className="hover:bg-muted/40 transition-colors odd:bg-transparent even:bg-muted/15" {...props}>{children}</tr>;
          }
        }}
      >
        {sanitizedContent}
      </ReactMarkdown>
    </div>
  );
}
