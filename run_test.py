#!/usr/bin/env python3
"""
Interactive test for Humanize AI
Run this script to test the multi-agent humanization pipeline.
Uses OpenRouter for access to GPT-4, Claude, Llama, and more.
"""

import os
import sys

print("=" * 60)
print("🚀 HUMANIZE AI - Multi-Agent Text Transformation")
print("   Powered by OpenRouter")
print("=" * 60)

# Get API key from environment or prompt
api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    print("\n🔑 OPENROUTER API KEY REQUIRED")
    print("   Get your free key at: https://openrouter.ai/keys")
    print("\nPlease enter your OpenRouter API key:")
    api_key = input("> ").strip()
    
    if not api_key:
        print("❌ No API key provided. Exiting.")
        sys.exit(1)
    
    os.environ["OPENROUTER_API_KEY"] = api_key

print("\n✅ API Key configured")

# Show available models
from crew import get_available_models

print("\n📋 Available Models:")
models = get_available_models()
for i, (short_name, full_name) in enumerate(models.items(), 1):
    print(f"   {i}. {short_name} ({full_name})")

print("\nSelect model (1-9) or press Enter for GPT-4o:")
model_choice = input("> ").strip()

model_list = list(models.keys())
if model_choice.isdigit() and 1 <= int(model_choice) <= len(model_list):
    selected_model = model_list[int(model_choice) - 1]
else:
    selected_model = "gpt-4o"

print(f"\n✅ Using model: {selected_model}")

# Sample AI text
SAMPLE_TEXT = """
Artificial Intelligence represents a transformative paradigm shift in the landscape of modern technology. It is crucial to understand that AI systems leverage sophisticated machine learning algorithms to facilitate comprehensive data analysis and decision-making processes. Furthermore, these robust computational frameworks utilize neural networks to deliver optimal results across various domains.

In today's fast-paced digital ecosystem, organizations must implement innovative AI solutions to enhance their operational efficiency. Additionally, the integration of AI technologies enables businesses to streamline their workflows and achieve synergy between human expertise and machine intelligence. It's important to note that successful AI adoption requires a holistic approach that considers both technical requirements and organizational dynamics.

The implementation of AI-driven solutions offers numerous advantages. These include improved accuracy in data processing, enhanced scalability of operations, and the ability to leverage predictive analytics for strategic planning. Moreover, AI systems can facilitate seamless automation of repetitive tasks, thereby empowering employees to focus on more creative and value-added activities.

In conclusion, the comprehensive utilization of artificial intelligence is essential for organizations seeking to maintain competitive advantage in the rapidly evolving technological landscape. By leveraging these innovative tools, businesses can optimize their operations and deliver superior outcomes for their stakeholders.
"""

print("\n" + "=" * 70)
print("🤖 ORIGINAL AI-GENERATED TEXT")
print("=" * 70)
print(SAMPLE_TEXT)

# Analyze original
from utils import analyze_text
print("\n📊 Analysis:")
analysis = analyze_text(SAMPLE_TEXT)
print(f"   Risk Score: {analysis['risk_score']}/100 ({analysis['risk_level']})")
print(f"   AI Words: {analysis['ai_word_count']}")
print(f"   AI Phrases: {analysis['ai_phrase_count']}")

# Ask which mode
print("\n" + "=" * 70)
print("🎯 SELECT PROCESSING MODE")
print("=" * 70)
print("\n1. Quick (1 agent, ~10 sec)")
print("2. Balanced (3 agents, ~30 sec) [RECOMMENDED]")
print("3. Full (7 agents, ~60 sec)")
print("\nEnter choice (1/2/3) or press Enter for Balanced:")

choice = input("> ").strip()
mode_map = {"1": "quick", "2": "balanced", "3": "full", "": "balanced"}
mode = mode_map.get(choice, "balanced")

print(f"\n✨ Running {mode.upper()} mode with {selected_model}...")
print("This may take a moment...\n")

# Run humanization
from crew import humanize_text

try:
    result = humanize_text(
        SAMPLE_TEXT,
        mode=mode,
        model=selected_model,
        verbose=True,
        use_openrouter=True,
        api_key=api_key
    )
    
    print("\n" + "=" * 70)
    print("✅ HUMANIZED RESULT")
    print("=" * 70)
    print(result)
    
    # Analyze result
    print("\n" + "=" * 70)
    print("📊 COMPARISON")
    print("=" * 70)
    result_analysis = analyze_text(result)
    print(f"\n   BEFORE → AFTER")
    print(f"   Risk Score: {analysis['risk_score']} → {result_analysis['risk_score']}")
    print(f"   AI Words: {analysis['ai_word_count']} → {result_analysis['ai_word_count']}")
    print(f"   Burstiness: {analysis['sentence_stats']['burstiness']}% → {result_analysis['sentence_stats']['burstiness']}%")
    print(f"   Contractions: {analysis['contraction_count']} → {result_analysis['contraction_count']}")
    
    # Save result
    with open("humanized_output.txt", "w") as f:
        f.write(result)
    print("\n📁 Result saved to humanized_output.txt")
    
    print("\n✅ TEST COMPLETED SUCCESSFULLY!")
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
