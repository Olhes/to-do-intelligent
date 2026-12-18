"use client";

import React from "react";

interface QuadrantCardProps {
  title: string;
  animateClass: string; // Clase de la animación del gradiente
  children?: React.ReactNode;
}

export const QuadrantCard: React.FC<QuadrantCardProps> = ({
  title,
  animateClass,
  children,
}) => {
  return (
    <div
      className={`relative p-6 rounded-[28px] border border-white/30 shadow-resin backdrop-blur-xl overflow-hidden min-h-[300px] flex flex-col transition-all duration-300 hover:border-white/50 ${animateClass}`}
    >
      {/* Reflejo de cristal superior (Efecto Resina Glossy) */}
      <div className="absolute inset-0 bg-gradient-to-br from-white/40 via-white/10 to-transparent pointer-events-none z-10" />

      {/* Sombra interna para dar profundidad de lente */}
      <div className="absolute inset-0 shadow-[inset_0_2px_15px_rgba(255,255,255,0.25)] pointer-events-none z-10" />

      {/* Título del Cuadrante */}
      <h2 className="text-white text-xl font-extrabold tracking-tight drop-shadow-[0_2px_4px_rgba(0,0,0,0.4)] mb-4 z-20 flex items-center gap-2">
        {title}
      </h2>

      {/* Tareas dentro del Cuadrante */}
      <div className="relative z-20 flex-1">
        {children || (
          <p className="text-white/60 italic text-sm font-medium">Sin tareas aquí</p>
        )}
      </div>
    </div>
  );
};