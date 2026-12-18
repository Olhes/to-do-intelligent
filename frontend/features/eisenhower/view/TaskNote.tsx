"use client";

import React, { useState } from "react";
import { FileText, Move } from "lucide-react";

interface TaskNoteProps {
  title: string;
  description: string;
  category?: string;
  onMove?: () => void;
  onOpenDetails?: () => void;
}

export const TaskNote: React.FC<TaskNoteProps> = ({
  title,
  description,
  category = "Casa",
  onMove,
  onOpenDetails,
}) => {
  return (
    <div
      className="relative p-5 my-3 bg-[#F4E4BC] text-[#3D2B1F] shadow-note transition-transform duration-200 hover:-translate-y-1 hover:rotate-1"
      style={{
        // Recorte poligonal para simular contorno roto/desgastado de pergamino viejo
        clipPath: `polygon(
          0% 2%, 5% 0%, 12% 3%, 18% 1%, 25% 4%, 32% 1%, 40% 3%, 48% 0%, 55% 3%, 62% 1%, 70% 4%, 78% 0%, 85% 3%, 92% 1%, 100% 4%,
          98% 15%, 100% 28%, 97% 40%, 99% 52%, 96% 65%, 100% 78%, 97% 90%, 100% 98%,
          92% 97%, 84% 100%, 75% 96%, 68% 99%, 60% 96%, 52% 100%, 43% 97%, 35% 99%, 28% 96%, 20% 100%, 12% 97%, 5% 99%, 0% 96%,
          3% 82%, 0% 70%, 4% 58%, 1% 45%, 3% 32%, 0% 18%, 2% 8%
        )`,
        backgroundImage: `radial-gradient(#E2CE9C 15%, transparent 16%), radial-gradient(#D3B980 15%, transparent 16%)`,
        backgroundSize: "60px 60px",
        backgroundPosition: "0 0, 30px 30px",
      }}
    >
      <div className="font-serif font-bold text-lg mb-1">{title}</div>
      <div className="font-serif text-sm opacity-90 mb-4">{description}</div>

      {/* Botones Flotantes Circulares */}
      <div className="flex justify-end gap-2 mt-2">
        <button
          onClick={onMove}
          className="flex items-center gap-1 px-3 py-1.5 text-xs font-sans font-bold bg-white/90 hover:bg-white text-slate-800 rounded-full border border-black/10 shadow-md transition-all duration-200 hover:scale-110"
        >
          <Move className="w-3.5 h-3.5" />
          Mover
        </button>

        <button
          onClick={onOpenDetails}
          className="p-1.5 bg-white/90 hover:bg-white text-slate-800 rounded-full border border-black/10 shadow-md transition-all duration-200 hover:scale-110"
          title="Ver detalle / Escribir"
        >
          <FileText className="w-4 h-4" />
        </button>
      </div>
    </div>
  );
};