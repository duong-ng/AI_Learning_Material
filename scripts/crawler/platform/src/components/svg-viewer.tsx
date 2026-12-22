"use client";

import React, { useState } from "react";
import { Sparkles, Code, Copy, Check } from "lucide-react";
import { Button } from "./ui/button";

interface SvgViewerProps {
  svgContent: string;
  title?: string;
}

export function SvgViewer({ svgContent, title = "Đồ họa Vector Trực Quan (SVG)" }: SvgViewerProps) {
  const [showCode, setShowCode] = useState(false);
  const [copied, setCopied] = useState(false);

  // Extract clean SVG content
  let cleanedSvg = svgContent.trim();
  const svgMatch = cleanedSvg.match(/<svg[\s\S]*?<\/svg>/i);
  if (svgMatch) {
    cleanedSvg = svgMatch[0];
  }

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(cleanedSvg);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      // ignore
    }
  };

  return (
    <div className="my-5 rounded-2xl border border-emerald-500/30 bg-[#0d1117]/95 shadow-xl overflow-hidden not-prose">
      {/* Header Bar */}
      <div className="flex items-center justify-between px-4 py-2.5 bg-slate-900/90 border-b border-emerald-500/20 text-xs">
        <div className="flex items-center gap-2 text-emerald-300 font-semibold">
          <Sparkles className="w-4 h-4 text-emerald-400" />
          <span>{title}</span>
        </div>
        <div className="flex items-center gap-1.5">
          <Button
            variant="ghost"
            size="sm"
            onClick={() => setShowCode(!showCode)}
            className="h-7 px-2.5 text-xs text-slate-300 hover:text-white hover:bg-slate-800 gap-1.5"
          >
            <Code className="w-3.5 h-3.5" />
            <span>{showCode ? "Xem đồ họa" : "Xem mã SVG"}</span>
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
                <span>Sao chép SVG</span>
              </>
            )}
          </Button>
        </div>
      </div>

      {/* Visual Render / Code toggle */}
      {showCode ? (
        <div className="p-4 bg-black/50 text-xs font-mono">
          <pre className="text-slate-300 overflow-x-auto whitespace-pre">{cleanedSvg}</pre>
        </div>
      ) : (
        <div className="p-6 overflow-x-auto flex justify-center items-center bg-gradient-to-b from-transparent to-black/20">
          <div
            className="max-w-full flex justify-center [&>svg]:max-w-full [&>svg]:h-auto shadow-inner rounded-xl"
            dangerouslySetInnerHTML={{ __html: cleanedSvg }}
          />
        </div>
      )}
    </div>
  );
}
