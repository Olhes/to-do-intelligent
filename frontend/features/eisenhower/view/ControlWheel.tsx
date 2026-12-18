"use client";

import React, { useState, useEffect } from "react";
import { createPortal } from "react-dom";
import { Pencil, Mic, User, Settings } from "lucide-react";
import { TaskCreator } from "@/components/TaskCreator";

interface ControlWheelProps {
  autoRotate?: boolean;
  onTaskCreated?: (task: any) => void;
}

export const ControlWheel = ({ autoRotate = true, onTaskCreated }: ControlWheelProps) => {
  const [activeSector, setActiveSector] = useState<string | null>(null);
  const [sway, setSway] = useState(0);

  useEffect(() => {
    if (!autoRotate) return;
    
    const interval = setInterval(() => {
      setSway((prev) => (prev + 0.02) % (Math.PI * 2));
    }, 50);
    return () => clearInterval(interval);
  }, [autoRotate]);

  const swayAngle = Math.sin(sway) * 10.5; // ±10.5 degrees sway

  return (
    <div 
      className={`absolute w-48 h-48 rounded-full bg-gradient-to-br from-slate-900/90 to-slate-800/90 border-4 border-white shadow-[0_0_50px_rgba(255,255,255,0.3)] z-30 overflow-hidden grid grid-cols-2 grid-rows-2 backdrop-blur-md transition-all duration-700 ease-in-out ${autoRotate ? 'top-1/2 left-1/2' : ''}`}
      style={{ transform: autoRotate ? `translate(-50%, -50%) rotate(${swayAngle}deg)` : 'translate(0, 0)' }}
    >
      
      {/* Sector 1: Entrada de Texto / IA */}
      <button
        onClick={() => setActiveSector("text")}
        className="group relative flex items-center justify-center bg-gradient-to-br from-rose-600/80 to-pink-700/80 rounded-tl-full hover:from-rose-500 hover:to-pink-600 hover:scale-105 hover:z-40 transition-all duration-300 ease-out hover:shadow-[inset_0_0_20px_rgba(255,255,255,0.4)]"
        title="Crear tarea con IA"
        style={{ transform: autoRotate ? `rotate(${-swayAngle}deg)` : 'rotate(0deg)' }}
      >
        <div className="flex items-center justify-center">
          <Pencil className="w-6 h-6 text-white group-hover:scale-125 transition-transform duration-200" />
        </div>
      </button>

      {/* Sector 2: Micrófono / Voz */}
      <button
        onClick={() => setActiveSector("voice")}
        className="group relative flex items-center justify-center bg-gradient-to-br from-blue-600/80 to-indigo-700/80 rounded-tr-full hover:from-blue-500 hover:to-indigo-600 hover:scale-105 hover:z-40 transition-all duration-300 ease-out hover:shadow-[inset_0_0_20px_rgba(255,255,255,0.4)]"
        title="Entrada de Voz (TTS)"
        style={{ transform: autoRotate ? `rotate(${-swayAngle}deg)` : 'rotate(0deg)' }}
      >
        <div className="flex items-center justify-center">
          <Mic className="w-6 h-6 text-white group-hover:scale-125 transition-transform duration-200" />
        </div>
      </button>

      {/* Sector 3: Perfil / Usuario */}
      <button
        onClick={() => setActiveSector("profile")}
        className="group relative flex items-center justify-center bg-gradient-to-br from-teal-500/80 to-emerald-700/80 rounded-bl-full hover:from-teal-400 hover:to-emerald-600 hover:scale-105 hover:z-40 transition-all duration-300 ease-out hover:shadow-[inset_0_0_20px_rgba(255,255,255,0.4)]"
        title="Perfil de Usuario"
        style={{ transform: autoRotate ? `rotate(${-swayAngle}deg)` : 'rotate(0deg)' }}
      >
        <div className="flex items-center justify-center">
          <User className="w-6 h-6 text-white group-hover:scale-125 transition-transform duration-200" />
        </div>
      </button>

      {/* Sector 4: Configuración */}
      <button
        onClick={() => setActiveSector("settings")}
        className="group relative flex items-center justify-center bg-gradient-to-br from-amber-500/80 to-orange-600/80 rounded-br-full hover:from-amber-400 hover:to-orange-500 hover:scale-105 hover:z-40 transition-all duration-300 ease-out hover:shadow-[inset_0_0_20px_rgba(255,255,255,0.4)]"
        title="Configuración"
        style={{ transform: autoRotate ? `rotate(${-swayAngle}deg)` : 'rotate(0deg)' }}
      >
        <div className="flex items-center justify-center">
          <Settings className="w-6 h-6 text-white group-hover:scale-125 transition-transform duration-200" />
        </div>
      </button>

      {activeSector === "text" && createPortal(
        <TaskCreator
          defaultOpen
          onTaskCreated={onTaskCreated}
          onClose={() => setActiveSector(null)}
        />,
        document.body
      )}

    </div>
  );
};