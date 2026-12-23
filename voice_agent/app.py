
import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode
from streamlit_autorefresh import st_autorefresh

from voice.speech_to_text import LiveVoiceProcessor


st.set_page_config(
    page_title="Grand Palace Resort | AI Receptionist",
    page_icon="🏨",
    layout="centered",
)

if "call_active" not in st.session_state:
    st.session_state.call_active = False


# DESIGN
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, #101827, #172b46);
        color: white;
    }

    .block-container {
        max-width: 600px;
        padding-top: 4rem;
        text-align: center;
    }

    header, footer, #MainMenu {
        visibility: hidden;
    }

    .hotel-name {
        font-size: 32px;
        font-weight: 750;
        color: white;
        margin-bottom: 5px;
        text-align: center;
    }

    .subtitle {
        color: #a9bdd6;
        font-size: 15px;
        margin-bottom: 55px;
        text-align: center;
    }

    .receptionist-circle {
        width: 145px;
        height: 145px;
        border-radius: 50%;
        background: linear-gradient(145deg, #294b75, #1d3555);
        border: 2px solid #5279a5;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 65px;
        margin: auto;
        box-shadow: 0 0 45px rgba(65, 130, 210, 0.22);
    }

    .receptionist-name {
        color: white;
        font-size: 25px;
        font-weight: 700;
        margin-top: 25px;
        text-align: center;
    }

    .status {
        color: #a9bdd6;
        font-size: 14px;
        margin-top: 8px;
        margin-bottom: 35px;
        text-align: center;
    }

    /* Make the one Streamlit button circular */
    div[data-testid="stButton"] button {
        width: 82px;
        height: 82px;
        min-height: 82px;
        border-radius: 50%;
        border: none;
        background: #2675e8;
        color: white;
        font-size: 32px;
        box-shadow: 0 5px 25px rgba(38, 117, 232, 0.4);
        padding: 0;
        transition: 0.2s;
    }

    div[data-testid="stButton"] button:hover {
        background: #3988fa;
        border: none;
        color: white;
        transform: scale(1.06);
    }

    div[data-testid="stButton"] button:focus {
        border: none;
        color: white;
        box-shadow: 0 0 0 4px rgba(75, 145, 255, 0.25);
    }

    /* Hide the embedded WebRTC control panel.
       The component remains mounted for audio processing. */
    iframe[title*="streamlit_webrtc"] {
        position: absolute !important;
        width: 1px !important;
        height: 1px !important;
        opacity: 0 !important;
        pointer-events: none !important;
    }

    [data-testid="stAudio"] {
        margin-top: 15px;
    }

    .footer-text {
        color: #8196b2;
        font-size: 12px;
        margin-top: 65px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    '<div class="hotel-name">🏨 Grand Palace Resort</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">AI Voice Receptionist</div>',
    unsafe_allow_html=True,
)


# RECEPTIONIST
st.markdown(
    '<div class="receptionist-circle">🎧</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="receptionist-name">Receptionist</div>',
    unsafe_allow_html=True,
)


if st.session_state.call_active:
    status_text = "🟢 Connected · Listening to you"
    button_text = "✕"
else:
    status_text = "Ready to assist you"
    button_text = "🎙"


st.markdown(
    f'<div class="status">{status_text}</div>',
    unsafe_allow_html=True,
)


# ONLY BUTTON ON THE SCREEN
if st.button(button_text, key="call_button"):
    st.session_state.call_active = not st.session_state.call_active
    st.rerun()


# WEBRTC CONNECTION
ctx = webrtc_streamer(
    key="grand-palace-live-call",
    mode=WebRtcMode.SENDONLY,
    desired_playing_state=st.session_state.call_active,
    audio_processor_factory=LiveVoiceProcessor,
    media_stream_constraints={
        "audio": {
            "echoCancellation": True,
            "noiseSuppression": True,
            "autoGainControl": True,
        },
        "video": False,
    },
    media_toggle_controls=False,
    async_processing=True,
)


# HANDLE VOICE
if ctx.state.playing:
    st_autorefresh(
        interval=500,
        key="grand-palace-call-refresh",
    )

    processor = ctx.audio_processor

    if processor is not None:

        # Show errors only, never show transcripts.
        events = processor.get_events()

        for event in events:
            if event["type"] == "error":
                error_message = event.get("message", "")

                if (
                    error_message
                    and error_message
                    != st.session_state.get("last_voice_error")
                ):
                    st.session_state["last_voice_error"] = error_message
                    st.error(error_message)

        # Get receptionist audio.
        new_audio = processor.get_audio_responses()

        if new_audio:
            st.session_state["current_receptionist_audio"] = new_audio[-1]

        current_audio = st.session_state.get(
            "current_receptionist_audio"
        )

        if current_audio:
            st.audio(
                current_audio,
                format="audio/mpeg",
                autoplay=True,
            )

else:
    st.session_state.pop("current_receptionist_audio", None)
    st.session_state.pop("last_voice_error", None)


# FOOTER
st.markdown(
    '<div class="footer-text">'
    'Grand Palace Resort · Powered by AI'
    '</div>',
    unsafe_allow_html=True,
)
