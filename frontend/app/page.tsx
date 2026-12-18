"use client";

import { useEffect, useState, useRef } from "react";
import { useSession, signOut } from "next-auth/react";
import { useRouter } from "next/navigation";
import { LogIn, LogOut } from "lucide-react";
import { EisenhowerMatrix } from "@/features/eisenhower/view/EisenhowerMatrix";
import { UserHeader } from "@/features/eisenhower/view/UserHeader";
import { Loader } from "@/components/Loader";
import { useInactivity } from "@/hooks/useInactivity";

export default function Home() {
  const { data: session } = useSession();
  const router = useRouter();
  const [isLoading, setIsLoading] = useState(true);
  const [showTunnel, setShowTunnel] = useState(false);
  const [isInitialLoad, setIsInitialLoad] = useState(true);
  const [summaryAudioUrl, setSummaryAudioUrl] = useState<string | null>(null);
  const [showPlayButton, setShowPlayButton] = useState(false);
  const audioRef = useRef<HTMLAudioElement>(null);
  const { isInactive, inactivityKey } = useInactivity(5); // 5 minutos de inactividad

  useEffect(() => {
    // Mostrar loader al inicio con fondo negro
    const timer = setTimeout(() => {
      // Iniciar el túnel mientras el loader sigue visible
      setShowTunnel(true);
      // Desvanecer el loader después de 1s
      setTimeout(() => {
        setIsLoading(false);
      }, 1000);
      // Ocultar el túnel después de 2.5s total
      setTimeout(() => {
        setShowTunnel(false);
      }, 2500);
    }, 2000); // Duración del loader inicial (2s)

    return () => clearTimeout(timer);
  }, []);

  useEffect(() => {
    // Reactivar loader cuando hay inactividad con fondo macbook
    if (isInactive && !isInitialLoad) {
      setIsLoading(true);
      setShowTunnel(false);
      setTimeout(() => {
        setShowTunnel(true);
        setTimeout(() => {
          setIsLoading(false);
          setShowTunnel(false);
        }, 2000);
      }, 2000);
    }
  }, [isInactive, inactivityKey, isInitialLoad]);

  // Marcar que ya no es el carga inicial después de la primera carga
  useEffect(() => {
    if (!isLoading && isInitialLoad) {
      setIsInitialLoad(false);
      
      // Reproducir resumen de tareas después de la animación inicial
      if (session) {
        console.log("Iniciando reproducción de resumen de tareas...");
        setTimeout(() => {
          const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
          console.log("API URL:", apiUrl);
          
          fetch(`${apiUrl}/api/assistant/summary`, {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
            },
            body: JSON.stringify({ include_audio: true, username: username }),
          })
            .then((res) => {
              console.log("Response status:", res.status);
              return res.json();
            })
            .then((data) => {
              console.log("Summary data:", data);
              if (data.audio_url) {
                const fullAudioUrl = `${apiUrl}${data.audio_url}`;
                setSummaryAudioUrl(fullAudioUrl);
                console.log("Audio URL set:", fullAudioUrl);
                
                // Intentar reproducir automáticamente
                setTimeout(() => {
                  if (audioRef.current) {
                    audioRef.current.play()
                      .then(() => {
                        console.log("Audio playing successfully");
                      })
                      .catch(err => {
                        console.error("Error playing audio (autoplay blocked):", err);
                        setShowPlayButton(true);
                      });
                  }
                }, 100);
              }
            })
        }, 3000); // Esperar 3s después de que termine la animación
      }
    }
  }, [isLoading, isInitialLoad, session]);

  const username = session?.user?.name || "Usuario";
  const userImage = session?.user?.image || undefined;

  return (
    <>
      {isLoading && <Loader isInitial={isInitialLoad} />}
      {showTunnel && <div className="tunnel-overlay" />}
      
      <div className="fixed top-6 left-1/2 -translate-x-1/2 z-50">
        {session ? (
          <button
            onClick={() => signOut()}
            className="flex items-center gap-2 bg-white/10 backdrop-blur-md border border-white/30 text-white px-5 py-2.5 rounded-lg hover:bg-white/20 transition-all shadow-lg"
          >
            <LogOut className="w-4 h-4" />
            Cerrar Sesión
          </button>
        ) : (
          <button
            onClick={() => router.push("/login")}
            className="flex items-center gap-2 bg-indigo-600/90 backdrop-blur-md border border-indigo-500/50 text-white px-5 py-2.5 rounded-lg hover:bg-indigo-500/90 hover:border-indigo-400/50 transition-all shadow-xl hover:shadow-2xl"
          >
            <LogIn className="w-4 h-4" />
            Login
          </button>
        )}
      </div>
      <main className="min-h-screen flex flex-col items-center justify-center pt-20 px-4">
        {session && <UserHeader username={username} userImage={userImage} />}
        
        {showPlayButton && summaryAudioUrl && (
          <button
            onClick={() => {
              if (audioRef.current) {
                audioRef.current.play();
                setShowPlayButton(false);
              }
            }}
            className="fixed bottom-8 right-8 z-50 flex items-center gap-2 bg-gradient-to-r from-rose-600 to-pink-600 text-white px-6 py-3 rounded-full shadow-lg hover:shadow-xl transition-all animate-bounce"
          >
            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon>
              <path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"></path>
            </svg>
            Escuchar resumen de tareas
          </button>
        )}
        
        {summaryAudioUrl && (
          <audio
            ref={audioRef}
            src={summaryAudioUrl}
            onEnded={() => console.log("Audio terminado")}
            onError={(e) => {
              console.log("Error reproduciendo audio:", e);
              setShowPlayButton(true);
            }}
          />
        )}
        
        <EisenhowerMatrix />
      </main>
    </>
  );
}
