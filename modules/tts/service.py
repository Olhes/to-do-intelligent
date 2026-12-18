import os
import re
import tempfile
from pocket_tts import TTSModel
import scipy.io.wavfile
import numpy as np
from typing import Optional

class TTSService:
    _model: Optional[TTSModel] = None
    _voice_state = None
    
    @classmethod
    def reload_model(cls):
        """Fuerza la recarga del modelo TTS"""
        cls._model = None
        cls._voice_state = None
        return cls.load_model()
    
    @classmethod
    def load_model(cls):
        """Carga el modelo TTS (singleton)"""
        if cls._model is None:
            cls._model = TTSModel.load_model()
            # No cargar voz aquí, se cargará dinámicamente en generate_audio
        return cls._model
    
    @classmethod
    def generate_audio(cls, text: str, voice_file: str = None) -> str:
        """
        Genera audio desde texto y retorna la ruta del archivo WAV
        
        Args:
            text: Texto a convertir a audio
            voice_file: Archivo de audio para clonar voz (opcional)
            
        Returns:
            Ruta del archivo WAV generado
        """
        print(f"TTSService: Iniciando generación de audio para texto: {text[:50]}...")
        try:
            model = cls.load_model()
            print(f"TTSService: Modelo cargado correctamente")

            # Si no se especifica voz, usar la clonada de static/voice.wav si existe
            if voice_file is None and os.path.exists("static/voice.wav"):
                voice_file = "static/voice.wav"

            # Si se especifica un archivo de voz, usarlo para clonar
            if voice_file and os.path.exists(voice_file):
                print(f"TTSService: Usando voz clonada desde {voice_file}")
                # Usar truncate=False para usar todo el audio (mejor calidad)
                voice_state = model.get_state_for_audio_prompt(voice_file, truncate=False)
            else:
                # Usar voz lola (español nativo) por defecto
                print(f"TTSService: Usando voz lola (español nativo)")
                voice_state = cls._model.get_state_for_audio_prompt("lola")
            
            # Trocear el texto en segmentos cortos para evitar el límite de ~50 tokens
            chunks = cls._split_text(text)
            segments = []
            for chunk in chunks:
                seg = model.generate_audio(voice_state, chunk, frames_after_eos=5, copy_state=True)
                segments.append(seg.numpy())
                print(f"TTSService: Segmento generado ({len(chunk.split())} palabras)")

            # Pausa breve entre segmentos para una transición natural
            silence = np.zeros(int(model.sample_rate * 0.15), dtype=np.float32)
            joined = []
            for i, seg in enumerate(segments):
                if i > 0:
                    joined.append(silence)
                joined.append(seg)
            audio_np = np.concatenate(joined)
            print(f"TTSService: Audio generado, samples: {len(audio_np)}")
            
            # Guardar en un archivo temporal
            temp_file = tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".wav",
                dir="static/audio"
            )
            
            # Crear directorio si no existe
            os.makedirs("static/audio", exist_ok=True)
            
            # Guardar audio como WAV
            scipy.io.wavfile.write(
                temp_file.name,
                model.sample_rate,
                audio_np
            )
            
            temp_file.close()
            print(f"TTSService: Audio guardado en {temp_file.name}")

            return temp_file.name
        except Exception as e:
            print(f"TTSService: Error generando audio: {e}")
            import traceback
            traceback.print_exc()
            raise

    @classmethod
    def _split_text(cls, text: str, max_words: int = 18) -> list:
        """Divide el texto en segmentos de ~max_words palabras (por oraciones y comas)"""
        # Primero por oraciones; las que excedan el límite se subdividen por comas
        sentences = [s.strip() for s in re.split(r'(?<=[.!?…])\s+', text.strip()) if s.strip()]
        if not sentences:
            sentences = [text.strip()]

        units = []
        for sentence in sentences:
            if len(sentence.split()) <= max_words:
                units.append(sentence)
            else:
                # subdividir por comas, manteniendo la coma al final de cada parte
                parts = [p.strip() for p in sentence.split(',') if p.strip()]
                for i, part in enumerate(parts):
                    part = part + (',' if i < len(parts) - 1 else '')
                    words = part.split()
                    if len(words) <= max_words:
                        units.append(part)
                    else:
                        # última opción: cortar por palabras
                        for j in range(0, len(words), max_words):
                            units.append(' '.join(words[j:j + max_words]))

        chunks = []
        current = ""
        for unit in units:
            candidate = f"{current} {unit}".strip()
            if len(candidate.split()) > max_words and current:
                chunks.append(current)
                current = unit
            else:
                current = candidate
        if current:
            chunks.append(current)
        return chunks
