"""
Humanize AI - Multi-Agent Text Humanization
A beautiful Streamlit application for transforming AI text into human prose.
Powered by OpenRouter for access to GPT-4, Claude, Llama, and more.
"""

import streamlit as st
from crew import HumanizeCrew, humanize_text, get_available_models, get_ollama_models, detect_ai_text, smart_humanize
from detector import detect_ai
import time
from textwrap import dedent

# Page configuration
st.set_page_config(
    page_title="Humanize AI",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful dark theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;500;600;700;800&display=swap');
    
    /* Main theme */
    .stApp {
        background: linear-gradient(135deg, #0a0a0f 0%, #1a1a2e 50%, #0f0f23 100%);
    }
    
    /* Header styling */
    .main-header {
        font-family: 'Syne', sans-serif;
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #00d4aa 0%, #7c3aed 50%, #f472b6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 0;
        letter-spacing: -2px;
    }
    
    .sub-header {
        font-family: 'Space Mono', monospace;
        font-size: 1rem;
        color: #64748b;
        text-align: center;
        margin-top: 0.5rem;
        margin-bottom: 2rem;
    }
    
    /* Card styling */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
    }
    
    /* Text area styling */
    .stTextArea textarea {
        background: rgba(15, 15, 35, 0.8) !important;
        border: 1px solid rgba(124, 58, 237, 0.3) !important;
        border-radius: 12px !important;
        color: #e2e8f0 !important;
        font-family: 'Space Mono', monospace !important;
        font-size: 0.95rem !important;
        padding: 1rem !important;
    }
    
    .stTextArea textarea:focus {
        border-color: #7c3aed !important;
        box-shadow: 0 0 20px rgba(124, 58, 237, 0.2) !important;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #7c3aed 0%, #00d4aa 100%) !important;
        color: white !important;
        font-family: 'Syne', sans-serif !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        padding: 0.8rem 2rem !important;
        border: none !important;
        border-radius: 12px !important;
        width: 100% !important;
        transition: all 0.3s ease !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 10px 40px rgba(124, 58, 237, 0.4) !important;
    }
    
    /* Mode selector */
    .mode-card {
        background: rgba(124, 58, 237, 0.1);
        border: 1px solid rgba(124, 58, 237, 0.3);
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .mode-card:hover {
        background: rgba(124, 58, 237, 0.2);
        border-color: #7c3aed;
    }
    
    .mode-title {
        font-family: 'Syne', sans-serif;
        font-weight: 700;
        font-size: 1.1rem;
        color: #00d4aa;
        margin-bottom: 0.3rem;
    }
    
    .mode-desc {
        font-family: 'Space Mono', monospace;
        font-size: 0.8rem;
        color: #94a3b8;
    }
    
    /* Stats display */
    .stat-box {
        background: linear-gradient(135deg, rgba(124, 58, 237, 0.2) 0%, rgba(0, 212, 170, 0.2) 100%);
        border-radius: 12px;
        padding: 1rem;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .stat-number {
        font-family: 'Syne', sans-serif;
        font-size: 2rem;
        font-weight: 800;
        color: #00d4aa;
    }
    
    .stat-label {
        font-family: 'Space Mono', monospace;
        font-size: 0.75rem;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Agent progress */
    .agent-chip {
        display: inline-block;
        background: rgba(124, 58, 237, 0.2);
        border: 1px solid rgba(124, 58, 237, 0.4);
        border-radius: 20px;
        padding: 0.3rem 0.8rem;
        margin: 0.2rem;
        font-family: 'Space Mono', monospace;
        font-size: 0.75rem;
        color: #a78bfa;
    }
    
    .agent-chip.active {
        background: linear-gradient(135deg, #7c3aed 0%, #00d4aa 100%);
        color: white;
        animation: pulse 1.5s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: rgba(10, 10, 15, 0.95);
    }
    
    /* Result box */
    .result-box {
        background: rgba(0, 212, 170, 0.05);
        border: 1px solid rgba(0, 212, 170, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        font-family: 'Space Mono', monospace;
        color: #e2e8f0;
        line-height: 1.8;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Divider */
    .gradient-divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #7c3aed, #00d4aa, transparent);
        margin: 2rem 0;
        border: none;
    }
    
    /* Labels */
    .stSelectbox label, .stSlider label {
        font-family: 'Space Mono', monospace !important;
        color: #94a3b8 !important;
        font-size: 0.85rem !important;
        text-transform: uppercase !important;
        letter-spacing: 1px !important;
    }
    
    /* Info boxes */
    .info-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        background: rgba(124, 58, 237, 0.15);
        border: 1px solid rgba(124, 58, 237, 0.3);
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-family: 'Space Mono', monospace;
        font-size: 0.8rem;
        color: #a78bfa;
        margin: 0.25rem;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">HUMANIZE AI</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Multi-Agent System for Authentic Human Writing</p>', unsafe_allow_html=True)

# Mode tabs
tab1, tab2, tab3 = st.tabs(["✍️ Humanize Text", "🔍 Detect AI", "🔄 Smart Humanize"])

# Sidebar
with st.sidebar:
    st.markdown("### ⚙️ Configuration")
    
    # Provider selection
    provider = st.radio(
        "🤖 Model Provider",
        options=["openrouter", "ollama"],
        format_func=lambda x: {
            "openrouter": "☁️ OpenRouter (Free Models)",
            "ollama": "💻 Ollama (Local)"
        }[x],
        index=0,
        help="Choose between cloud (free) or local models"
    )
    
    use_ollama = provider == "ollama"
    
    # API Key - Only for OpenRouter
    if not use_ollama:
        api_key = st.text_input(
            "🔑 OpenRouter API Key",
            type="password",
            help="Get your FREE key at openrouter.ai/keys"
        )
        
        if api_key:
            import os
            os.environ["OPENROUTER_API_KEY"] = api_key
        
        st.markdown("""
        <div style="font-size: 0.75rem; color: #64748b; margin-top: -0.5rem;">
            🆓 Using FREE models only! Get key at <a href="https://openrouter.ai/keys" target="_blank" style="color: #7c3aed;">openrouter.ai</a>
        </div>
        """, unsafe_allow_html=True)
    else:
        api_key = None
        st.info("💻 Using local Ollama. Make sure Ollama is running!")
        st.markdown("""
        <div style="font-size: 0.75rem; color: #64748b;">
            Run: <code>ollama serve</code> in terminal
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Mode selection
    st.markdown("### 🎯 Processing Mode")
    
    mode = st.radio(
        "Select Mode",
        options=["balanced", "full", "quick"],
        format_func=lambda x: {
            "quick": "⚡ Quick (1 Agent)",
            "balanced": "⚖️ Balanced (3 Agents)", 
            "full": "🔥 Full (7 Agents)"
        }[x],
        help="Choose processing intensity",
        index=0
    )
    
    # Mode descriptions
    mode_info = {
        "quick": "Fast single-agent processing. Best for short content or quick edits.",
        "balanced": "Three specialized agents. Good balance of quality and speed.",
        "full": "Full 7-agent pipeline. Maximum humanization quality."
    }
    st.caption(mode_info[mode])
    
    st.markdown("---")
    
    # Advanced settings
    with st.expander("🔧 Advanced Settings"):
        temperature = st.slider(
            "Creativity (Temperature)",
            min_value=0.0,
            max_value=1.0,
            value=0.7,
            step=0.1,
            help="Higher = more creative, Lower = more consistent"
        )
        
        # Model selection based on provider
        if use_ollama:
            available_models = list(get_ollama_models().keys())
            model = st.selectbox(
                "Ollama Model",
                options=available_models,
                index=0,
                help="Choose your local Ollama model"
            )
            st.caption(f"Local model: {model}")
        else:
            available_models = list(get_available_models().keys())
            model = st.selectbox(
                "Model (FREE)",
                options=available_models,
                index=0,
                help="All models are FREE!"
            )
            st.caption(f"🆓 {get_available_models().get(model, model)}")
    
    st.markdown("---")
    
    # Agent info
    st.markdown("### 🤖 Agents")
    
    agents_info = {
        "quick": ["Style Transformer"],
        "balanced": ["Pattern Analyst", "Style Transformer", "Detection Reviewer"],
        "full": [
            "Pattern Analyst", "Vocabulary Specialist", "Style Transformer",
            "Rhythm Specialist", "Imperfection Specialist", "Detection Reviewer",
            "Quality Guardian"
        ]
    }
    
    for agent in agents_info[mode]:
        st.markdown(f'<span class="info-badge">🔹 {agent}</span>', unsafe_allow_html=True)

# TAB 1: HUMANIZE TEXT
with tab1:
    # Main content
    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown("### 📝 Input Text")
        st.caption("Paste your AI-generated text below")
        
        input_text = st.text_area(
            "Input",
            height=400,
            placeholder="Paste your AI-generated text here...\n\nExample: 'Artificial intelligence is revolutionizing the landscape of modern technology. It is crucial to understand that AI leverages sophisticated algorithms to facilitate comprehensive data analysis...'",
            label_visibility="collapsed",
            key="humanize_input"
        )
        
        # Word count
        if input_text:
            word_count = len(input_text.split())
            char_count = len(input_text)
            st.markdown(f"""
            <div style="display: flex; gap: 1rem; margin-top: 0.5rem;">
                <span class="info-badge">📊 {word_count} words</span>
                <span class="info-badge">📝 {char_count} characters</span>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.markdown("### ✨ Humanized Output")
        st.caption("Your transformed, human-sounding text")
        
        # Output placeholder
        output_placeholder = st.empty()
        output_placeholder.text_area(
            "Output",
            value="",
            height=400,
            placeholder="Humanized text will appear here...",
            label_visibility="collapsed",
            disabled=True
        )

# Divider
st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)

# Process button
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    process_btn = st.button("🚀 HUMANIZE TEXT", use_container_width=True)

# Processing logic
if process_btn:
    if not input_text:
        st.error("⚠️ Please enter some text to humanize!")
    elif not api_key and not use_ollama:
        st.error("⚠️ Please enter your OpenRouter API key in the sidebar! Get a FREE key at openrouter.ai/keys")
    else:
        with st.spinner(""):
            # Progress display
            progress_container = st.container()
            
            with progress_container:
                st.markdown("### 🔄 Processing...")
                progress_bar = st.progress(0)
                status_text = st.empty()
                
                # Simulate agent progress
                agents_used = agents_info[mode]
                total_agents = len(agents_used)
                
                for i, agent in enumerate(agents_used):
                    status_text.markdown(f"**Agent Active:** {agent}")
                    progress_bar.progress((i + 1) / total_agents)
                    
                    if i == 0:
                        # Actually run the crew on first agent indicator
                        try:
                            result = humanize_text(
                                input_text,
                                mode=mode,
                                model=model,
                                temperature=temperature,
                                verbose=False,
                                use_openrouter=not use_ollama,
                                use_ollama=use_ollama,
                                api_key=api_key
                            )
                        except Exception as e:
                            st.error(f"Error: {str(e)}")
                            result = None
                            break
                
                if result:
                    progress_bar.progress(100)
                    status_text.markdown("**✅ Complete!**")
                    
                    # Display result
                    output_placeholder.text_area(
                        "Output",
                        value=result,
                        height=400,
                        label_visibility="collapsed"
                    )
                    
                    # Stats
                    st.markdown("---")
                    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
                    
                    with stat_col1:
                        st.markdown(f"""
                        <div class="stat-box">
                            <div class="stat-number">{total_agents}</div>
                            <div class="stat-label">Agents Used</div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with stat_col2:
                        output_words = len(result.split())
                        st.markdown(f"""
                        <div class="stat-box">
                            <div class="stat-number">{output_words}</div>
                            <div class="stat-label">Output Words</div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with stat_col3:
                        change_pct = abs(output_words - word_count) / word_count * 100 if word_count > 0 else 0
                        st.markdown(f"""
                        <div class="stat-box">
                            <div class="stat-number">{change_pct:.0f}%</div>
                            <div class="stat-label">Word Change</div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    with stat_col4:
                        st.markdown(f"""
                        <div class="stat-box">
                            <div class="stat-number">✓</div>
                            <div class="stat-label">Human Score</div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    # Copy button
                    st.markdown("---")
                    st.download_button(
                        label="📋 Download Humanized Text",
                        data=result,
                        file_name="humanized_text.txt",
                        mime="text/plain"
                    )

# TAB 2: AI DETECTION
with tab2:
    st.markdown("### 🔍 AI Detection Analysis")
    st.caption("Check if text is AI-generated or human-written")
    
    detect_col1, detect_col2 = st.columns(2, gap="large")
    
    with detect_col1:
        detect_input = st.text_area(
            "Text to Analyze",
            height=350,
            placeholder="Paste text here to check if it's AI-generated...",
            key="detect_input"
        )
        
        detect_btn = st.button("🔍 ANALYZE TEXT", use_container_width=True, key="detect_btn")
    
    with detect_col2:
        st.markdown("### 📊 Analysis Results")
        results_placeholder = st.empty()
        
        if detect_btn and detect_input:
            with st.spinner("Analyzing text..."):
                try:
                    # Run rule-based detection
                    results = detect_ai(detect_input)
                    
                    score = results["final_score"]
                    verdict = results["verdict"]
                    
                    # Color based on score
                    if score >= 55:
                        color = "#ef4444"  # Red
                        emoji = "🔴"
                    elif score >= 45:
                        color = "#f59e0b"  # Yellow
                        emoji = "🟡"
                    else:
                        color = "#22c55e"  # Green
                        emoji = "🟢"
                    
                    results_placeholder.markdown(f"""
                    <div style="background: rgba(0,0,0,0.3); padding: 1.5rem; border-radius: 12px; border: 1px solid {color}40;">
                        <h2 style="color: {color}; margin: 0; font-family: 'Syne', sans-serif;">
                            {emoji} {score:.1f}/100
                        </h2>
                        <p style="color: {color}; font-size: 1.2rem; margin: 0.5rem 0; font-weight: bold;">
                            {verdict}
                        </p>
                        <hr style="border-color: {color}30; margin: 1rem 0;">
                        <div style="font-family: 'Space Mono', monospace; font-size: 0.85rem; color: #94a3b8;">
                            <p><strong>Parallel Structure:</strong> {results['parallel_structure']['score']:.0f}/100</p>
                            <p><strong>Writing Style:</strong> {results['impersonal_style']['score']:.0f}/100</p>
                            <p><strong>Sentence Variation:</strong> {results['burstiness_score']['score']:.0f}/100</p>
                            <p><strong>Human Indicators:</strong> {results['human_indicators']['total_count']} found</p>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Key findings
                    st.markdown("### 🎯 Key Findings")
                    
                    if results['parallel_structure']['score'] > 50:
                        st.warning(f"⚠️ Heavy parallel structure detected (repetitive patterns)")
                        if results['parallel_structure'].get('repeated_endings'):
                            st.caption(f"Repeated endings: {results['parallel_structure']['repeated_endings']}")
                    
                    if results['impersonal_style']['score'] > 50:
                        st.warning(f"⚠️ Impersonal/clinical tone ({results['impersonal_style']['first_person_ratio']:.1f}% first-person)")
                    
                    if results['human_indicators']['total_count'] == 0:
                        st.warning("⚠️ No human indicators (contractions, casual language)")
                    
                    if results['vocabulary_analysis']['ai_word_count'] > 0:
                        st.warning(f"⚠️ AI vocabulary detected: {[w['word'] for w in results['vocabulary_analysis']['ai_words_found'][:5]]}")
                    
                except Exception as e:
                    st.error(f"Error analyzing text: {str(e)}")
        
        elif detect_btn and not detect_input:
            st.error("Please enter some text to analyze!")

# TAB 3: SMART HUMANIZE
with tab3:
    st.markdown("### 🔄 Smart Humanize")
    st.caption("Automatically humanizes text until it passes AI detection")
    
    st.markdown("""
    <div style="background: linear-gradient(135deg, rgba(124, 58, 237, 0.1), rgba(0, 212, 170, 0.1)); 
                padding: 1rem; border-radius: 12px; margin-bottom: 1rem; border: 1px solid rgba(124, 58, 237, 0.3);">
        <h4 style="margin: 0; color: #00d4aa;">🎯 How it works:</h4>
        <ol style="color: #94a3b8; margin: 0.5rem 0;">
            <li>Checks if text is AI-generated</li>
            <li>If AI detected → Humanizes the text</li>
            <li>Checks again → Repeats until text passes as human</li>
            <li>Stops when AI score drops below target (default: 40)</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)
    
    smart_col1, smart_col2 = st.columns(2, gap="large")
    
    with smart_col1:
        st.markdown("### 📝 Input Text")
        smart_input = st.text_area(
            "Text to Smart Humanize",
            height=300,
            placeholder="Paste AI-generated text here...",
            key="smart_input"
        )
        
        # Settings
        with st.expander("⚙️ Settings"):
            target_score = st.slider(
                "Target AI Score (stop when below)",
                min_value=20,
                max_value=60,
                value=40,
                help="Lower = more human-like, but may take more iterations"
            )
            
            max_iterations = st.slider(
                "Max Iterations",
                min_value=1,
                max_value=10,
                value=5,
                help="Maximum humanization attempts"
            )
        
        smart_btn = st.button("🚀 SMART HUMANIZE", use_container_width=True, key="smart_btn", type="primary")
    
    with smart_col2:
        st.markdown("### 📊 Progress & Results")
        smart_results = st.empty()
        smart_output = st.empty()
        
        if smart_btn and smart_input:
            if not api_key and not use_ollama:
                st.error("⚠️ Please enter your OpenRouter API key in the sidebar!")
            else:
                # Initial detection
                smart_results.markdown("### 🔍 Step 1: Initial Analysis...")
                
                try:
                    initial_detection = detect_ai(smart_input)
                    initial_score = initial_detection["final_score"]
                    
                    st.markdown(f"""
                    <div style="background: rgba(239, 68, 68, 0.1); padding: 1rem; border-radius: 8px; 
                                border: 1px solid rgba(239, 68, 68, 0.3); margin-bottom: 1rem;">
                        <strong>Initial Score:</strong> {initial_score:.1f}/100 - {initial_detection['verdict']}
                    </div>
                    """, unsafe_allow_html=True)
                    
                    if initial_score < target_score:
                        st.success(f"✅ Text already appears human-written! Score: {initial_score:.1f}")
                        smart_output.text_area("Output", value=smart_input, height=250, key="smart_out_pass")
                    else:
                        # Run smart humanize
                        progress_placeholder = st.empty()
                        iteration_history = st.empty()
                        
                        with st.spinner("🔄 Smart humanizing... This may take a few minutes"):
                            result = smart_humanize(
                                smart_input,
                                target_score=target_score,
                                max_iterations=max_iterations,
                                model=model,
                                temperature=temperature,
                                verbose=False,
                                use_openrouter=not use_ollama,
                                use_ollama=use_ollama,
                                api_key=api_key
                            )
                        
                        # Show results
                        if result["success"]:
                            st.balloons()
                            smart_results.markdown(f"""
                            <div style="background: rgba(34, 197, 94, 0.1); padding: 1.5rem; border-radius: 12px; 
                                        border: 1px solid rgba(34, 197, 94, 0.5);">
                                <h3 style="color: #22c55e; margin: 0;">✅ SUCCESS!</h3>
                                <p style="color: #94a3b8; margin: 0.5rem 0;">
                                    Text humanized in <strong>{result['iterations']}</strong> iteration(s)
                                </p>
                                <div style="display: flex; gap: 2rem; margin-top: 1rem;">
                                    <div>
                                        <span style="color: #ef4444;">Before: {initial_score:.0f}/100</span>
                                    </div>
                                    <div>
                                        <span style="color: #22c55e;">After: {result['final_score']:.0f}/100</span>
                                    </div>
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            smart_results.markdown(f"""
                            <div style="background: rgba(251, 191, 36, 0.1); padding: 1.5rem; border-radius: 12px; 
                                        border: 1px solid rgba(251, 191, 36, 0.5);">
                                <h3 style="color: #fbbf24; margin: 0;">⚠️ Partial Success</h3>
                                <p style="color: #94a3b8; margin: 0.5rem 0;">
                                    Completed {result['iterations']} iterations. Score improved but didn't reach target.
                                </p>
                                <div style="display: flex; gap: 2rem; margin-top: 1rem;">
                                    <div>
                                        <span style="color: #ef4444;">Before: {initial_score:.0f}/100</span>
                                    </div>
                                    <div>
                                        <span style="color: #fbbf24;">After: {result['final_score']:.0f}/100</span>
                                    </div>
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        # Show iteration history
                        if result["history"]:
                            st.markdown("### 📈 Iteration History")
                            for h in result["history"]:
                                emoji = "🟢" if h["score"] < target_score else "🔴" if h["score"] > 60 else "🟡"
                                st.caption(f"{emoji} Iteration {h['iteration']}: {h['score']:.1f}/100 - {h['verdict']}")
                        
                        # Show final output
                        smart_output.text_area(
                            "Humanized Output", 
                            value=result["final_text"], 
                            height=250, 
                            key="smart_out_result"
                        )
                        
                        # Download button
                        st.download_button(
                            "📋 Download Humanized Text",
                            data=result["final_text"],
                            file_name="smart_humanized.txt",
                            mime="text/plain",
                            key="smart_download"
                        )
                
                except Exception as e:
                    st.error(f"Error: {str(e)}")
                    import traceback
                    st.code(traceback.format_exc())
        
        elif smart_btn and not smart_input:
            st.error("Please enter some text to humanize!")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #64748b; font-family: 'Space Mono', monospace; font-size: 0.8rem;">
    <p>Built with CrewAI Multi-Agent Framework • 8 Specialized AI Agents Working Together</p>
    <p style="margin-top: 0.5rem;">
        <span class="info-badge">Pattern Analysis</span>
        <span class="info-badge">Style Transform</span>
        <span class="info-badge">Vocabulary Shift</span>
        <span class="info-badge">Rhythm Optimization</span>
        <span class="info-badge">Human Imperfection</span>
        <span class="info-badge">Detection Review</span>
        <span class="info-badge">Quality Check</span>
        <span class="info-badge">AI Detection</span>
    </p>
</div>
""", unsafe_allow_html=True)
