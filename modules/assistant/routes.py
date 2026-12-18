import streamlit as st
from modules.assistant.controller import AssistantController
from modules.assistant.model import SummaryRequest
from database.preferences_repository import PreferencesRepository


class AssistantRoutes:
    """Rutas/endpoints para el módulo de asistente en Streamlit"""
    
    def __init__(self, controller: AssistantController = None):
        self.controller = controller or AssistantController()
    
    def handle_generate_summary(self, include_audio: bool = False, force_refresh: bool = False):
        try:
            if include_audio:
                result = self.controller.get_summary_with_audio()
                print(f"[LOG] Resumen generado: {result['text'][:100]}...")
            else:
                result = self.controller.get_summary_text_only()
                result['audio'] = None

            # No guardar en session_state para evitar que se muestre
        except Exception as e:
            print(f"[LOG] Error al generar el resumen: {e}")
            return

        if include_audio and result.get('audio'):
            # Guardar audio en session_state
            st.session_state.audio_bytes = result['audio']
            
            # Intentar autoplay directo (probablemente bloqueado por el navegador)
            st.audio(result['audio'], format='audio/mp3', autoplay=True)
            
            # Ocultar el reproductor de audio con CSS
            st.markdown("""
            <style>
                div[data-testid="stAudio"] {
                    display: none !important;
                }
            </style>
            """, unsafe_allow_html=True)


    def render_assistant_ui(self):
        """Renderiza la experiencia automática del asistente (invisible)"""
        prefs_repo = PreferencesRepository()
        
        # Cargar preferencia de audio de la base de datos
        if 'audio_permission' not in st.session_state:
            saved_permission = prefs_repo.get_preference('audio_enabled', 'false')
            st.session_state.audio_permission = saved_permission == 'true'
        
        audio_permission = st.checkbox(
            "🔊 Permitir que el asistente te hable al cargar la página",
            value=st.session_state.audio_permission
        )
        
        # Detectar cambio en el checkbox y guardar en base de datos
        if audio_permission != st.session_state.audio_permission:
            st.session_state.audio_permission = audio_permission
            prefs_repo.save_preference('audio_enabled', 'true' if audio_permission else 'false')
            
            if audio_permission:
                # Generar y reproducir audio cuando se marca el checkbox
                self.handle_generate_summary(include_audio=True)
        elif audio_permission and 'audio_bytes' not in st.session_state:
            # Si ya estaba marcado, generar audio al cargar
            self.handle_generate_summary(include_audio=True)
        
        # Botón de respaldo si el audio no se reproduce automáticamente
        if audio_permission and 'audio_bytes' in st.session_state:
            if st.button("🔊 Reproducir resumen", key="play_audio"):
                st.audio(st.session_state.audio_bytes, format='audio/mp3', autoplay=True)