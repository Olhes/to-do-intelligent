"use client";

import { useState } from "react";
import { Volume2, Loader2 } from "lucide-react";

interface AudioPlayerProps {
  text: string;
  autoPlay?: boolean;
}

export const AudioPlayer: React.FC<AudioPlayerProps> = ({ text, autoPlay = false }) => {
  const [audioUrl, setAudioUrl] = useState<string | null>(null);
  const [isGenerating, setIsGenerating] = useState(false);
  const [isPlaying, setIsPlaying] = useState(false);

  const generateAudio = async () => {
    setIsGenerating(true);
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/api/tts/generate`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ text }),
      });

      if (!response.ok) {
        throw new Error("Error generando audio");
      }

      const data = await response.json();
      setAudioUrl(`${process.env.NEXT_PUBLIC_API_URL}${data.audio_url}`);
    } catch (error) {
      console.error("Error:", error);
    } finally {
      setIsGenerating(false);
    }
  };

  const handlePlay = () => {
    if (audioUrl) {
      const audio = new Audio(audioUrl);
      audio.play();
      setIsPlaying(true);
      audio.onended = () => setIsPlaying(false);
    }
  };

  if (autoPlay && !audioUrl && !isGenerating) {
    generateAudio();
  }

  return (
    <div className="flex items-center gap-2">
      {isGenerating ? (
        <button
          disabled
          className="flex items-center gap-2 bg-white/10 backdrop-blur-md border border-white/30 text-white px-4 py-2 rounded-lg opacity-50"
        >
          <Loader2 className="w-4 h-4 animate-spin" />
          Generando audio...
        </button>
      ) : audioUrl ? (
        <button
          onClick={handlePlay}
          disabled={isPlaying}
          className="flex items-center gap-2 bg-white/10 backdrop-blur-md border border-white/30 text-white px-4 py-2 rounded-lg hover:bg-white/20 transition-all disabled:opacity-50"
        >
          <Volume2 className="w-4 h-4" />
          {isPlaying ? "Reproduciendo..." : "Reproducir"}
        </button>
      ) : (
        <button
          onClick={generateAudio}
          className="flex items-center gap-2 bg-white/10 backdrop-blur-md border border-white/30 text-white px-4 py-2 rounded-lg hover:bg-white/20 transition-all"
        >
          <Volume2 className="w-4 h-4" />
          Generar audio
        </button>
      )}
    </div>
  );
};
