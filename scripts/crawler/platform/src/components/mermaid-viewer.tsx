"use client";

import React, { useEffect, useRef, useState, useId } from "react";
import mermaid from "mermaid";
import { Network, Code, Copy, Check, AlertTriangle, RefreshCw } from "lucide-react";
import { Button } from "./ui/button";

interface MermaidViewerProps {
  chart: string;
}

export function MermaidViewer({ chart }: MermaidViewerProps) {
  const containerRef = useRef<HTMLDivElement>(null);
  const [svgHtml, setSvgHtml] = useState<string>("");
  const [error, setError] = useState<string | null>(null);
  const [showCode, setShowCode] = useState<boolean>(false);
  const [copied, setCopied] = useState<boolean>(false);
  const uniqueId = useId().replace(/:/g, "_");

  useEffect(() => {
    let isMounted = true;

    async function renderChart() {
      if (!chart.trim()) return;
      try {
        setError(null);
        mermaid.initialize({
          startOnLoad: false,
          theme: "dark",
          securityLevel: "loose",
          fontFamily: "ui-sans-serif, system-ui, sans-serif",
          themeVariables: {
            darkMode: true,
            background: "#0d1117",
            primaryColor: "#4f46e5",
            primaryTextColor: "#f8fafc",
            primaryBorderColor: "#6366f1",
            lineColor: "#94a3b8",
            secondaryColor: "#059669",
            tertiaryColor: "#d97706",
          },
        });

        const id = `mermaid_${uniqueId}_${Date.now()}`;
        const { svg } = await mermaid.render(id, chart);
        if (isMounted) {
          setSvgHtml(svg);
        }
      } catch (err: any) {
        console.warn("Mermaid render error:", err);
        if (isMounted) {
          setError(err?.message || "Không thể dựng sơ đồ Mermaid.");
        }
      }
    }

    renderChart();

    return () => {
      isMounted = false;
    };
  }, [chart, uniqueId]);

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(chart);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      // ignore
    }
  };

  return (
    <div className="my-5 rounded-2xl border border-indigo-500/30 bg-[#0d1117]/95 shadow-xl overflow-hidden not-prose">
      {/* Header bar */}
      <div className="flex items-center justify-between px-4 py-2.5 bg-slate-900/90 border-b border-indigo-500/20 text-xs">
        <div className="flex items-center gap-2 text-indigo-300 font-semibold">
          <Network className="w-4 h-4 text-indigo-400" />
          <span>Sơ đồ kiến trúc & Quy trình (Mermaid Diagram)</span>
        </div>
        <div className="flex items-center gap-1.5">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => setShowCode(!showCode)}
            className="h-7 px-2.5 text-xs text-slate-300 hover:text-white hover:bg-slate-800 gap-1.5"
          >
            <Code className="w-3.5 h-3.5" />
            <span>{showCode ? "Ẩn mã nguồn" : "Xem mã Mermaid"}</span>
          </Button>
          <Button
            variant="ghost"
            size="sm"
            onClick={handleCopy}
            className="h-7 px-2.5 text-xs text-slate-300 hover:text-white hover:bg-slate-800 gap-1.5"
          >
            {copied ? (
              <>
                <Check className="w-3.5 h-3.5 text-emerald-400" />
                <span className="text-emerald-400 font-medium">Đã sao chép!</span>
              </>
            ) : (
              <>
                <Copy className="w-3.5 h-3.5" />
                <span>Sao chép</span>
              </>
            )}
          </Button>
        </div>
      </div>

      {/* Render Area */}
      {error ? (
        <div className="p-4 space-y-3">
          <div className="flex items-center gap-2 text-xs text-rose-300 bg-rose-950/30 border border-rose-500/30 rounded-xl p-3">
            <AlertTriangle className="w-4 h-4 text-rose-400 shrink-0" />
            <span>{error}</span>
          </div>
          <pre className="p-3 bg-black/40 rounded-xl font-mono text-xs text-slate-300 overflow-x-auto whitespace-pre">
            {chart}
          </pre>
        </div>
      ) : (
        <div className="p-6 overflow-x-auto flex justify-center items-center min-h-[160px] bg-gradient-to-b from-transparent to-black/20">
          {svgHtml ? (
            <div
              ref={containerRef}
              className="w-full flex justify-center max-w-full [&>svg]:max-w-full [&>svg]:h-auto"
              dangerouslySetInnerHTML={{ __html: svgHtml }}
            />
          ) : (
            <div className="flex items-center gap-2 text-xs text-muted-foreground animate-pulse">
              <RefreshCw className="w-3.5 h-3.5 animate-spin" />
              <span>Đang kết xuất sơ đồ trực quan...</span>
            </div>
          )}
        </div>
      )}

      {/* Code Toggle Area */}
      {showCode && !error && (
        <div className="p-4 border-t border-slate-800 bg-black/50 text-xs font-mono">
          <pre className="text-slate-300 overflow-x-auto whitespace-pre">{chart}</pre>
        </div>
      )}
    </div>
  );
}
