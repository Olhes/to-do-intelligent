"use client";

import { useState } from "react";
import { Pencil, Loader2, Volume2 } from "lucide-react";

interface TaskCreatorProps {
  onTaskCreated?: (task: any) => void;
  defaultOpen?: boolean;
  onClose?: () => void;
}

export const TaskCreator: React.FC<TaskCreatorProps> = ({ onTaskCreated, defaultOpen = false, onClose }) => {
  const [isOpen, setIsOpen] = useState(defaultOpen);
  const [content, setContent] = useState("");
  const [includeAudio, setIncludeAudio] = useState(true);
  const [isCreating, setIsCreating] = useState(false);
  const [audioUrl, setAudioUrl] = useState<string | null>(null);

  const handleCreate = async () => {
    if (!content.trim()) return;

    setIsCreating(true);
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/api/tasks/create`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          content,
          include_audio: includeAudio,
        }),
      });

      if (!response.ok) {
        throw new Error("Error creando tarea");
      }

      const task = await response.json();
      setAudioUrl(task.audio_url);
      setContent("");
      
      if (onTaskCreated) {
        onTaskCreated(task);
      }
      if (onClose) {
        onClose();
      }

      // Reproducir audio automáticamente si se generó
      if (task.audio_url) {
        const audio = new Audio(`${process.env.NEXT_PUBLIC_API_URL}${task.audio_url}`);
        audio.play();
      }
    } catch (error) {
      console.error("Error:", error);
    } finally {
      setIsCreating(false);
    }
  };

  const handlePlayAudio = () => {
    if (audioUrl) {
      const audio = new Audio(`${process.env.NEXT_PUBLIC_API_URL}${audioUrl}`);
      audio.play();
    }
  };

  if (!isOpen) {
    return (
      <button
        onClick={() => setIsOpen(true)}
        className="flex items-center gap-2 bg-gradient-to-br from-rose-600/90 to-pink-700/90 text-white px-6 py-3 rounded-xl hover:from-rose-500 hover:to-pink-600 transition-all shadow-lg hover:shadow-xl"
      >
        <Pencil className="w-5 h-5" />
        Crear Tarea con IA
      </button>
    );
  }

  return (
    <div className="fixed inset-0 z-[100] bg-slate-950/60 backdrop-blur-md flex items-center justify-center p-4">
      <div className="w-full max-w-md rounded-2xl border border-white/20 bg-white/10 backdrop-blur-xl shadow-[0_0_40px_rgba(255,255,255,0.15)] p-6">
        <h3 className="text-2xl font-bold text-white mb-1">Crear Tarea</h3>
        <p className="text-white/60 text-sm mb-4">La IA clasificará su urgencia, importancia y categoría</p>

        <textarea
          value={content}
          onChange={(e) => setContent(e.target.value)}
          placeholder="Escribe tu tarea aquí..."
          className="w-full h-32 bg-white/10 border border-white/20 rounded-xl p-4 text-white placeholder-white/50 focus:outline-none focus:ring-2 focus:ring-rose-500/60 focus:border-rose-400/50 resize-none transition-all"
        />

        <div className="flex items-center gap-3 mt-4">
          <input
            type="checkbox"
            id="includeAudio"
            checked={includeAudio}
            onChange={(e) => setIncludeAudio(e.target.checked)}
            className="w-5 h-5 rounded bg-white/10 border-white/20 text-rose-500 focus:ring-rose-500/60"
          />
          <label htmlFor="includeAudio" className="text-white/80 text-sm flex items-center gap-2 cursor-pointer">
            <Volume2 className="w-4 h-4 text-rose-300" />
            Generar audio con Pocket TTS
          </label>
        </div>

        <div className="flex gap-3 mt-6">
          <button
            onClick={() => {
              setIsOpen(false);
              if (onClose) onClose();
            }}
            className="flex-1 bg-white/10 text-white px-4 py-2.5 rounded-xl border border-white/15 hover:bg-white/20 transition-all"
          >
            Cancelar
          </button>
          <button
            onClick={handleCreate}
            disabled={isCreating || !content.trim()}
            className="flex-1 bg-gradient-to-r from-rose-600/90 to-pink-600/90 text-white px-4 py-2.5 rounded-xl hover:from-rose-500 hover:to-pink-500 transition-all disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-2 shadow-[0_0_15px_rgba(244,63,94,0.3)]"
          >
            {isCreating ? (
              <>
                <Loader2 className="w-4 h-4 animate-spin" />
                Creando...
              </>
            ) : (
              "Crear Tarea"
            )}
          </button>
        </div>

        {audioUrl && (
          <button
            onClick={handlePlayAudio}
            className="w-full mt-4 bg-white/10 text-white px-4 py-2.5 rounded-xl border border-white/15 hover:bg-white/20 transition-all flex items-center justify-center gap-2"
          >
            <Volume2 className="w-4 h-4" />
            Reproducir Audio
          </button>
        )}
      </div>
    </div>
  );
};
