import streamlit as st
import time
import numpy as np
import plotly.graph_objects as go

# 1. Page Configuration & Colorful Custom Styling
st.set_page_config(
    page_title="VitalsPulse AI",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS to inject vibrant, colorful styling
st.markdown("""
<style>
    /* Main Background & Fonts */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e4e8f0 100%);
    }
    
    /* Colorful Headers */
    .main-title {
        font-size: 40px !important;
        font-weight: 800;
        background: linear-gradient(45deg, #00b4db, #0083b0, #ff4e50);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 20px;
    }
    
    /* Vibrant Cards */
    .metric-card {
        background-color: #ffffff;
        border-left: 5px solid #00b4db;
        border-radius: 8px;
        padding: 20px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        margin-bottom: 15px;
    }
    
    .voice-card { border-left-color: #ff4e50; }
    .vision-card { border-left-color: #f9d423; }
    .wearable-card { border-left-color: #2ecc71; }
    
    /* Section Headers */
    h2, h3 {
        color: #2c3e50 !important;
        font-family: 'Helvetica Neue', sans-serif;
    }
</style>
""", unsafe_allow_html=True)

# 2. Sidebar Navigation
st.sidebar.image("https://img.icons8.com/clouds/100/000000/medical-heart.png", width=80)
st.sidebar.markdown("<h2 style='color:#0083b0;'>VitalsPulse Navigation</h2>", unsafe_allow_html=True)
page = st.sidebar.radio("Go to:", ["🏠 Dashboard & Triage", "🎙️ Vocal Biomarker Analysis", "📸 Visual/Selfie Analytics", "⌚ Wearable Sync"])

# Privacy Safeguard Notice (Data Privacy Compliance Layer)
st.sidebar.info("🔒 **HIPAA & GDPR Compliant:** All biometric processing occurs locally. Audio and video streams are ephemeral and never stored on remote servers.")

# 3. Main Dashboard Page
if page == "🏠 Dashboard & Triage":
    st.markdown("<h1 class='main-title'>🩺 Silent Symptoms Prediction Engine</h1>", unsafe_allow_html=True)
    st.subheader("Your everyday non-clinical data, analyzed for hidden chronic risks.")
    
    # Quick Status Summary Row
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class='metric-card voice-card'>
            <h4 style='color:#ff4e50; margin:0;'>Vocal Risk Index</h4>
            <p style='font-size:24px; font-weight:bold; margin:10px 0;'>Moderate Alert (42%)</p>
            <small style='color:#7f8c8d;'>Slight micro-tremor detected in voice audio.</small>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class='metric-card vision-card'>
            <h4 style='color:#f39c12; margin:0;'>Ocular/Skin Index</h4>
            <p style='font-size:24px; font-weight:bold; margin:10px 0;'>Healthy (12%)</p>
            <small style='color:#7f8c8d;'>Sclera and skin perfusion levels within baseline tolerances.</small>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown("""
        <div class='metric-card wearable-card'>
            <h4 style='color:#2ecc71; margin:0;'>Autonomic Sync Index</h4>
            <p style='font-size:24px; font-weight:bold; margin:10px 0;'>Attention Needed</p>
            <small style='color:#7f8c8d;'>Resting Heart Rate Variability (HRV) has dropped by 18% over 5 days.</small>
        </div>
        """, unsafe_allow_html=True)

    # Risk Forecast Visualization (Using Plotly)
    st.write("### 📈 Chronological Organ System Risk Trend")
    categories = ['Cardiovascular', 'Pulmonary', 'Renal Efficiency', 'Metabolic Rate', 'Neurological Stability']
    
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
          r=[35, 60, 20, 15, 42],
          theta=categories,
          fill='toself',
          name='Current Week Risk Profiles',
          fillcolor='rgba(0, 180, 219, 0.4)',
          line=dict(color='#0083b0')
    ))
    fig.update_layout(
      polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
      showlegend=False,
      template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

# 4. Track 1: Vocal Biomarkers
elif page == "🎙️ Vocal Biomarker Analysis":
    st.markdown("<h1 class='main-title' style='background: linear-gradient(45deg, #ff4e50, #f9d423); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>🎙️ Audio & Vocal Biomarker Pipeline</h1>", unsafe_allow_html=True)
    st.write("Analyzing fundamental frequency variations ($f_0$), jitter, and shimmer to evaluate potential fluid retention around lungs or respiratory fatigue.")
    
    audio_file = st.file_uploader("Upload a 10-second voice recording reading a standard paragraph:", type=["wav", "mp3", "m4a"])
    
    if audio_file is not None:
        st.audio(audio_file, format='audio/wav')
        with st.spinner("Executing Audio Feature Extraction (FFT, Mel-Spectrogram & Jitter matrices)..."):
            time.sleep(2.5) # Simulating ML processing inference
            
        st.success("Analysis Complete!")
        
        # Display extracted mockup metrics
        c1, c2 = st.columns(2)
        c1.metric(label="Voice Jitter Percentage", value="1.42%", delta="0.25% vs Baseline (Elevated)")
        c2.metric(label="Fundamental Frequency Stability", value="94.2 Hz", delta="-3.1 Hz (Slight Vocal Fatigue)")
        
        st.warning("⚠️ **System Insight:** Minor acoustic dampening detected. Could correlate to early sub-clinical pulmonary congestion or exhaustion. Log voice daily to calibrate trends.")

# 5. Track 2: Vision Analytics
elif page == "📸 Visual/Selfie Analytics":
    st.markdown("<h1 class='main-title' style='background: linear-gradient(45deg, #f9d423, #ff4e50); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>📸 Computer Vision Selfie Diagnostics</h1>", unsafe_allow_html=True)
    st.write("Scanning video frames for microscopic jaundice (sclera color shifts), paleness (anemia indicators), or orbital edema (early signs of kidney duress).")
    
    img_file = st.file_uploader("Upload a clear facial selfie or short video clip:", type=["jpg", "png", "mp4"])
    
    if img_file is not None:
        st.image(img_file, caption='Uploaded Facial Biometrics Data Stream', width=350)
        with st.spinner("Isolating Regions of Interest (ROI) via Facial Mesh Landmarks..."):
            time.sleep(3)
            
        st.info("💡 **Computer Vision Output:** Sclera hue tracking is within normal chromatic ranges. No micro-jaundice detected. Peripheral blood oxygenation estimates via skin pixel variance appear stable at 98%.")

# 6. Track 3: Wearable Integration
elif page == "⌚ Wearable Sync":
    st.markdown("<h1 class='main-title' style='background: linear-gradient(45deg, #2ecc71, #00b4db); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>⌚ Consumer Wearable Non-Clinical Syncer</h1>", unsafe_allow_html=True)
    st.write("Aggregating passive metric telemetry: Heart Rate Variability (HRV), sleep staging architectures, and resting breathing rates.")
    
    wearable_source = st.selectbox("Choose Wearable Cloud Provider API Gateway", ["Apple HealthKit", "Fitbit Web API", "Garmin Connect", "Google Health Connect"])
    
    if st.button(f"Pull Telemetry Streams from {wearable_source}"):
        progress_bar = st.progress(0)
        for i in range(100):
            time.sleep(0.02)
            progress_bar.progress(i + 1)
            
        st.success("Successfully ingested 30 days of continuous multi-sensor telemetry data arrays.")
        
        # Render a dummy trend graph
        chart_data = np.random.randn(30, 2) + [62, 45]
        st.line_chart(chart_data)
        st.caption("Visualizing 30-day cross-reference trends between Resting Heart Rate (Blue) and Respiratory Rate (Orange).")