"use client";

import { useState } from "react";
import { signIn } from "next-auth/react";
import { useRouter } from "next/navigation";
import { LogIn, Chrome } from "lucide-react";

export default function LoginPage() {
  const router = useRouter();
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleOAuthLogin = async (provider: string) => {
    setLoading(true);
    setError("");
    try {
      await signIn(provider, { callbackUrl: "/" });
    } catch (error) {
      setError(`Error al iniciar sesión con ${provider}`);
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center p-4">
      <div className="w-full max-w-md">
        <div className="bg-white/10 backdrop-blur-xl border border-white/30 rounded-3xl p-8 shadow-2xl">
          <div className="text-center mb-8">
            <div className="w-16 h-16 bg-gradient-to-br from-fuchsia-500 to-cyan-500 rounded-2xl mx-auto mb-4 flex items-center justify-center shadow-lg">
              <LogIn className="w-8 h-8 text-white" />
            </div>
            <h1 className="text-3xl font-bold text-white mb-2">Bienvenido</h1>
            <p className="text-white/70">Inicia sesión con Google para acceder</p>
          </div>

          {/* Botón OAuth Google */}
          <button
            onClick={() => handleOAuthLogin("google")}
            disabled={loading}
            className="w-full bg-white text-gray-800 font-semibold py-4 rounded-xl hover:bg-gray-100 transition-all duration-300 shadow-lg hover:shadow-xl disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-3"
          >
            <Chrome className="w-5 h-5" />
            {loading ? "Conectando con Google..." : "Continuar con Google"}
          </button>

          {error && (
            <div className="mt-4 bg-red-500/20 border border-red-500/50 rounded-xl p-3 text-red-200 text-sm">
              {error}
            </div>
          )}

          <div className="mt-6 text-center text-white/50 text-sm">
            <p>Usando Google OAuth para autenticación segura</p>
          </div>
        </div>
      </div>
    </div>
  );
}
