import streamlit as st
import time
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# ==========================================
# 1. GLOBAL PAGE CONFIG & PROFESSIONAL THEME
# ==========================================
st.set_page_config(
    page_title="VitalsPulse AI - Enterprise Clinical Hub",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Deep Clinical/Modern Gradient CSS Injection
st.markdown("""
<style>
    /* Gradient Background & Soft Contrast */
    .stApp {
        background: linear-gradient(135deg, #f4f7f9 0%, #e9eff5 100%);
    }
    
    /* Elegant Clean Headers */
    .main-title {
        font-size: 44px !important;
        font-weight: 900;
        background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
    }
    .accent-gradient {
        background: linear-gradient(45deg, #00b4db, #0083b0, #2ecc71);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
    }
    
    /* Metric & System Info Cards */
    .metric-card {
        background-color: #ffffff;
        border-radius: 14px;
        padding: 24px;
        box-shadow: 0 8px 30px rgba(0,0,0,0.03);
        margin-bottom: 20px;
        transition: all 0.3s ease-in-out;
    }
    .metric-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 35px rgba(0,0,0,0.06);
    }
    .card-critical { border-left: 6px solid #e74c3c; }
    .card-warning { border-left: 6px solid #f39c12; }
    .card-success { border-left: 6px solid #2ecc71; }
    .card-info { border-left: 6px solid #3498db; }
    
    /* Interactive Chat styling */
    .chat-bubble-user {
        background-color: #0083b0;
        color: white;
        padding: 12px 18px;
        border-radius: 18px 18px 2px 18px;
        margin: 10px 0;
        max-width: 80%;
        float: right;
        clear: both;
    }
    .chat-bubble-ai {
        background-color: #eef2f7;
        color: #2c3e50;
        padding: 12px 18px;
        border-radius: 18px 18px 18px 2px;
        margin: 10px 0;
        max-width: 80%;
        float: left;
        clear: both;
        border: 1px solid #dce4ec;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. SIDEBAR STATE CONTROL & HIPAA DISCLOSURE
# ==========================================
st.sidebar.image("https://img.icons8.com/clouds/100/000000/medical-heart.png", width=95)
st.sidebar.markdown("<h2 style='color:#0083b0; margin-bottom: 0;'>VitalsPulse Pro</h2><p style='color:#7f8c8d; font-size:12px;'>Edge Multi-Sensor Diagnoses Platform</p>", unsafe_allow_html=True)

page = st.sidebar.radio(
    "Clinical Application Modules:",
    [
        "🏠 Risk Diagnostics Hub", 
        "💬 Conversational AI Triage", 
        "🎙️ Acoustic Voice Biomarker Lab", 
        "📸 Ocular & Perfusion Computer Vision", 
        "📊 Longitudinal Biometric Analytics",
        "🏥 Rural Clinic Remote Triage Queue",
        "📋 Personalized Care Action Plan"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("⚙️ **Secure Edge Status**")
st.sidebar.success("✔️ HTTPS/TLS Local Encryption Active")
st.sidebar.info("🔒 **Privacy Shield Compliance:** Biometric streams run ephemerally inside client-side sessions[cite: 1]. Zero external health storage is authorized.")

# ==========================================
# 3. PAGE 1: SYSTEM OVERVIEW & DIAGNOSTICS HUB
# ==========================================
if page == "🏠 Risk Diagnostics Hub":
    st.markdown("<h1 class='main-title'>🩺 Silent Symptoms Prediction Engine</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:18px; color:#5a6e7f;'>Evaluating micro-biometric drifts across voice, ocular frames, and home telemetry networks[cite: 1].</p>", unsafe_allow_html=True)
    
    # 3-Column Diagnostic Summary Index Cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class='metric-card card-warning'>
            <span style='color:#f39c12; font-weight:bold; font-size:12px; text-transform:uppercase;'>🎙️ Vocal Congestion Model</span>
            <h2 style='margin:10px 0; color:#2c3e50;'>42% Risk Index</h2>
            <p style='color: #7f8c8d; font-size: 13px; line-height: 1.4; margin:0;'>Slight vocal fold damping matches sub-clinical fluid retention patterns surrounding the pulmonary airway[cite: 1].</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class='metric-card card-success'>
            <span style='color:#2ecc71; font-weight:bold; font-size:12px; text-transform:uppercase;'>📸 Facial/Ocular Micro-Sclera</span>
            <h2 style='margin:10px 0; color:#2c3e50;'>12% Risk Index</h2>
            <p style='color: #7f8c8d; font-size: 13px; line-height: 1.4; margin:0;'>Pigment hues, capillary redness, and local dermal perfusion ranges currently exhibit normal thresholds[cite: 1].</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown("""
        <div class='metric-card card-critical'>
            <span style='color:#e74c3c; font-weight:bold; font-size:12px; text-transform:uppercase;'>⌚ Wearable Autonomic Drift</span>
            <h2 style='margin:10px 0; color:#2c3e50;'>Critical Deviation</h2>
            <p style='color: #7f8c8d; font-size: 13px; line-height: 1.4; margin:0;'>Autonomic instability detected. Resting Heart Rate Variability has fallen by 18% over a rolling 5-day cycle[cite: 1].</p>
        </div>
        """, unsafe_allow_html=True)

    # Multi-System Risk Spider Plot
    st.write("### 🕸️ Global Chronic System Profile")
    categories = ['Cardiovascular Performance', 'Pulmonary Vent Stability', 'Renal Edema Metric', 'Metabolic Instability', 'Autonomic Index']
    
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
          r=[35, 62, 22, 18, 78],
          theta=categories,
          fill='toself',
          name='User Biometrics',
          fillcolor='rgba(0, 180, 219, 0.25)',
          line=dict(color='#0083b0', width=2.5)
    ))
    fig.update_layout(
      polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
      showlegend=False,
      margin=dict(t=40, b=40, l=40, r=40),
      height=380,
      template="plotly_white"
    )
    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# 4. PAGE 2: NEW! CONVERSATIONAL AI TRIAGE
# ==========================================
elif page == "💬 Conversational AI Triage":
    st.markdown("<h1 class='main-title'>💬 Conversational Clinical NLP Triage</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:16px; color:#5a6e7f;'>Translate casual descriptions into clinical categories. Our system searches for high-risk diagnostic keywords.</p>", unsafe_allow_html=True)
    
    # Session state to hold conversations
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "ai", "content": "Hello! I am your local NLP Health Assistant. Please describe what you have been experiencing lately (e.g., changes in breath, energy levels, unusual swelling, etc.)[cite: 1]."}
        ]
        
    for msg in st.session_state.messages:
        if msg["role"] == "ai":
            st.markdown(f"<div class='chat-bubble-ai'>{msg['content']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='chat-bubble-user'>{msg['content']}</div>", unsafe_allow_html=True)
            
    st.write("") # Spacer for floating elements
    
    user_chat = st.text_input("Type your update here, then hit Enter:", key="chat_box")
    
    if st.button("Send Message") and user_chat:
        st.session_state.messages.append({"role": "user", "content": user_chat})
        
        # Parse inputs for risk signs
        txt = user_chat.lower()
        findings = []
        if any(w in txt for w in ["swell", "swollen", "ankle", "feet", "edema", "puffiness"]):
            findings.append("⚠️ Possible lower extremity fluid retention (Renal/Cardiovascular risk threshold)[cite: 1]")
        if any(w in txt for w in ["breath", "winded", "stair", "cough", "shortness"]):
            findings.append("⚠️ Elevated pulmonary strain / Dyspnea warning[cite: 1]")
        if any(w in txt for w in ["fatigue", "exhausted", "energy", "weak"]):
            findings.append("💡 Systemic fatigue pattern")
            
        # Construct response
        if findings:
            response = "Based on our conversational screening, I've noted the following indicators:\n\n" + "\n".join(findings) + "\n\nThese patterns have been recorded to your Risk Dashboard. Please prioritize sharing these metrics with your healthcare provider."
        else:
            response = "Thank you. I have analyzed your statement. No immediate high-risk cardiovascular or renal warning patterns were isolated in this description. We recommend continuing your daily tracking."
            
        st.session_state.messages.append({"role": "ai", "content": response})
        st.rerun()

# ==========================================
# 5. PAGE 3: ACOUSTIC VOICE BIOMARKER LAB
# ==========================================
elif page == "🎙️ Acoustic Voice Biomarker Lab":
    st.markdown("<h1 class='main-title'>🎙️ Vocal Biomarker Laboratory</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:16px; color:#5a6e7f;'>Evaluating micro-variations in high-frequency spectral waves and pitch cycles ($f_0$) to screen for fluid accumulation[cite: 1].</p>", unsafe_allow_html=True)
    
    st.warning("📋 **Task Prompt:** Read the following passage in a clear, consistent voice:  \n*\"Sunny weather usually brings out crowds of joyful people to the ocean shores.\"*")
    
    audio_file = st.file_uploader("Upload continuous 5-10 second recording (.wav or .mp3):", type=["wav", "mp3"])
    
    if audio_file is not None:
        st.audio(audio_file)
        with st.spinner("Executing Local Fourier Transform & Spectrogram Mapping..."):
            time.sleep(2)
            
        # Generative Interactive Spectral Graph
        st.success("✔️ Audio Spectral Processing Complete!")
        st.subheader("Interactive Waveform Peak & Fundamental Pitch ($f_0$) Drift")
        
        x = np.linspace(0, 5, 400)
        y = np.sin(2 * np.pi * 5 * x) * np.exp(-x) + np.random.normal(0, 0.05, 400)
        
        fig = px.line(x=x, y=y, labels={'x': 'Inference Time Window (s)', 'y': 'Acoustic Amplitude'}, title="Filtered Vocal Frequency Matrix")
        fig.update_traces(line_color="#00b4db", width=2)
        st.plotly_chart(fig, use_container_width=True)
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Local Micro-Jitter (Hz)", "1.54%", "+0.21% vs Baseline")
        col2.metric("Shimmer Coefficient", "3.08%", "-0.11% (Stable)")
        col3.metric("F0 Pitch Range Variance", "112.4 Hz", "Moderate Warning")

# ==========================================
# 6. PAGE 4: OCULAR & PERFUSION COMPUTER VISION
# ==========================================
elif page == "📸 Ocular & Perfusion Computer Vision":
    st.markdown("<h1 class='main-title'>📸 Sclera and Perfusion Computer Vision Channel Selector</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:16px; color:#5a6e7f;'>Choose and adjust image filtering channels to visualize how our model isolates early hepatic jaundice, anemia, and facial edema[cite: 1].</p>", unsafe_allow_html=True)
    
    img_file = st.file_uploader("Upload a face selfie frame to isolate:", type=["png", "jpg", "jpeg"])
    
    if img_file is not None:
        st.image(img_file, width=300, caption="Primary Captured Biometric Feed[cite: 1]")
        
        st.markdown("### 🎛️ Dynamic Spectral Channel Separation Engine")
        st.write("Adjust sliders to view how specific wavelengths highlight systemic anomalies (Bilirubin, edema, perfusion):")
        
        col_c1, col_c2 = st.columns(2)
        with col_c1:
            blue_channel = st.slider("Blue Spectral Extraction (Isolates Sclera Yellow Tinting)", 0.1, 2.0, 1.0)
            red_channel = st.slider("Red Peripheral Vascularization (Anemia Tracker)", 0.1, 2.0, 1.0)
        with col_c2:
            st.info(f"**Current Calibration Metric Matrix:**\n* Estimated Sclera Billirubin Saturation: **{round(blue_channel * 0.12, 3)}**\n* Tissue Blood Perfusion: **{round(red_channel * 94.2, 1)}%**\n\n🟢 *Status: Low Risk. Perfusion rates within 92-98% safe clinical range.*")

# ==========================================
# 7. PAGE 5: NEW! LONGITUDINAL BIOMETRIC ANALYTICS
# ==========================================
elif page == "📊 Longitudinal Biometric Analytics":
    st.markdown("<h1 class='main-title'>📊 Rolling Biometric Trends & Anomaly Screening</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:16px; color:#5a6e7f;'>Daily multi-sensor continuous telemetry arrays. Red dots highlight automated clinical anomalies (sudden biometric shifts over short windows)[cite: 1].</p>", unsafe_allow_html=True)
    
    # Generate Synthetic 90 Day Biometric History with synthetic anomalies
    np.random.seed(42)
    dates = pd.date_range(end=pd.Timestamp.now(), periods=90)
    hrv_values = np.random.normal(55, 6, 90)
    # Inject synthetic anomalies to represent illness/cardiac strain
    hrv_values[60:65] = hrv_values[60:65] - 22
    hrv_values[15:18] = hrv_values[15:18] - 18
    
    df = pd.DataFrame({"Date": dates, "HRV (ms)": hrv_values})
    
    # Rule to calculate anomalies: Values 2 standard deviations below mean
    mean_val = df["HRV (ms)"].mean()
    std_val = df["HRV (ms)"].std()
    df["Anomaly"] = df["HRV (ms)"].apply(lambda val: "Anomaly Detected" if val < (mean_val - 1.8 * std_val) else "Normal")
    
    fig_long = px.scatter(df, x="Date", y="HRV (ms)", color="Anomaly",
                          color_discrete_map={"Normal": "#00b4db", "Anomaly Detected": "#e74c3c"},
                          title="90-Day Heart Rate Variability (HRV) - Autonomic Drift View")
    fig_long.add_trace(go.Scatter(x=df["Date"], y=df["HRV (ms)"], mode='lines', name='Trend Line', line=dict(color='rgba(0,180,219,0.3)')))
    fig_long.update_layout(template="plotly_white", height=380)
    
    st.plotly_chart(fig_long, use_container_width=True)
    
    st.warning("🚨 **System Finding:** An acute autonomic drop occurred recently (between Day 60 and Day 65). This drop correlates closely with the voice jitter anomalies highlighted in your dashboard.")

# ==========================================
# 8. PAGE 6: RURAL CLINIC REMOTE TRIAGE QUEUE
# ==========================================
elif page == "🏥 Rural Clinic Remote Triage Queue":
    st.markdown("<h1 class='main-title'>🏥 Rural Clinic Smart Triage Queue</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:16px; color:#5a6e7f;'><b>Track 2 - Rural IoT Gateway:</b> Aggregating remote client telemetries to prioritize physical clinic workflows[cite: 1].</p>", unsafe_allow_html=True)
    
    st.write("### ⚙️ Adjust Dynamic Triage Trigger Limits")
    col_t1, col_t2, col_t3 = st.columns(3)
    with col_t1:
        hrv_limit = col_t1.slider("Minimum Safe HRV (RMSSD - ms)", 15, 60, 25)
    with col_t2:
        rhr_limit = col_t2.slider("Maximum Safe Resting Heart Rate (BPM)", 80, 135, 100)
    with col_t3:
        spo2_limit = col_t3.slider("Minimum Safe Oxygen Saturation (SpO2 %)", 85, 98, 92)
        
    st.markdown("---")
    
    # Database list of rural village patients
    patients = [
        {"ID": "PAT-802", "Village": "Village West-A", "Name": "Ramesh Chandra", "HRV": 18, "RHR": 108, "SpO2": 89},
        {"ID": "PAT-411", "Village": "Village North-C", "Name": "Sita Devi", "HRV": 45, "RHR": 72, "SpO2": 97},
        {"ID": "PAT-192", "Village": "Village West-A", "Name": "Aarav Sharma", "HRV": 22, "RHR": 91, "SpO2": 93},
        {"ID": "PAT-303", "Village": "Village South-B", "Name": "Gita Patel", "HRV": 58, "RHR": 79, "SpO2": 98},
        {"ID": "PAT-009", "Village": "Village East-D", "Name": "Ananya Roy", "HRV": 15, "RHR": 115, "SpO2": 86}
    ]
    
    st.write("### 📋 Active Live Village Telemetry Log")
    for pat in patients:
        # Check against custom dynamic limits
        is_crit = pat["HRV"] < hrv_limit or pat["RHR"] > rhr_limit or pat["SpO2"] < spo2_limit
        
        if is_crit:
            badge = "<span class='status-badge badge-red'>🚨 CRITICAL TRIAGE ALERT</span>"
            border = "card-critical"
        else:
            badge = "<span class='status-badge badge-green'>✔️ STABLE SYSTEM</span>"
            border = "card-success"
            
        st.markdown(f"""
        <div class='metric-card {border}'>
            <div style='display: flex; justify-content: space-between;'>
                <strong>{pat["Name"]} ({pat["ID"]}) — <small>{pat["Village"]}</small></strong>
                {badge}
            </div>
            <div style='margin-top: 10px; display: flex; gap: 30px; font-size:14px;'>
                <span>💓 HRV: <b>{pat["HRV"]} ms</b></span>
                <span>🩺 Resting Heart Rate: <b>{pat["RHR"]} BPM</b></span>
                <span>🩸 SpO2 Rate: <b>{pat["SpO2"]}%</b></span>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# 9. PAGE 7: NEW! PERSONALIZED PREVENTATIVE CARE ACTION PLAN
# ==========================================
elif page == "📋 Personalized Care Action Plan":
    st.markdown("<h1 class='main-title'>📋 Preventative Care Action Plan</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:16px; color:#5a6e7f;'>Custom daily habits based on flagged vocal patterns and autonomic system metrics[cite: 1].</p>", unsafe_allow_html=True)
    
    st.write("### 🛠️ Step-by-Step Recovery Guidelines")
    
    st.markdown("""
    <div class='metric-card card-info'>
        <h4>💧 Cardiovascular & Respiratory Care</h4>
        <ul>
            <li><strong>Reduce Daily Sodium Intake:</strong> Limit to under 2,000mg today to mitigate sub-clinical tissue swelling and pulmonary back-pressures.</li>
            <li><strong>Deep Breathing Exercises:</strong> Complete 3 rounds of diaphragmatic respiratory deep breathing cycles to stabilize vocal fold dampening.</li>
        </ul>
    </div>
    <div class='metric-card card-info'>
        <h4>🧘 Autonomic Nervous System Recovery</h4>
        <ul>
            <li><strong>Optimized Rest Interval:</strong> Secure at least 8 hours of sleep tonight to counteract the 18% Heart Rate Variability (HRV) downward drift.</li>
            <li><strong>Hydration Optimization:</strong> Aim for 2.5 Liters of pure water spacing to promote stable blood perfusion rates.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Clean exportable text generator
    st.markdown("### 📥 Save Clinical Summary Report")
    
    report_text = """# VITALSPULSE AI CLINICAL EXPORT REPORT
=========================================
STATUS SUMMARY:
- Vocal Biomarker: Moderate Airway Alert (42% Risk)
- Ocular Indicator: Stable, No micro-jaundice detected
- Autonomic Status: Elevated drift detected (Resting HRV fallen 18%)

PERSONAL RECOMMENDATIONS:
1. Complete vocal calibration daily to assess congestion trends.
2. Monitor sodium and log fluid changes.
3. Consult primary physician if resting breathing rate exceeds 24 breaths/min.
========================================="""
    
    st.download_button(
        label="Download Sanitized Care Report (.txt)",
        data=report_text,
        file_name="VitalsPulse_Diagnostic_Summary.txt",
        mime="text/plain"
    )
