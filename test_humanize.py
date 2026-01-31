"""
Test script for Humanize AI
Tests the humanization pipeline with sample AI-generated text.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Check for API key
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("❌ ERROR: No OPENAI_API_KEY found!")
    print("Please create a .env file with: OPENAI_API_KEY=your_key_here")
    exit(1)

print("✅ API Key found")

# Sample AI-generated text (typical ChatGPT style)
SAMPLE_AI_TEXT = """
Artificial Intelligence represents a transformative paradigm shift in the landscape of modern technology. It is crucial to understand that AI systems leverage sophisticated machine learning algorithms to facilitate comprehensive data analysis and decision-making processes. Furthermore, these robust computational frameworks utilize neural networks to deliver optimal results across various domains.

In today's fast-paced digital ecosystem, organizations must implement innovative AI solutions to enhance their operational efficiency. Additionally, the integration of AI technologies enables businesses to streamline their workflows and achieve synergy between human expertise and machine intelligence. It's important to note that successful AI adoption requires a holistic approach that considers both technical requirements and organizational dynamics.

The implementation of AI-driven solutions offers numerous advantages. These include improved accuracy in data processing, enhanced scalability of operations, and the ability to leverage predictive analytics for strategic planning. Moreover, AI systems can facilitate seamless automation of repetitive tasks, thereby empowering employees to focus on more creative and value-added activities.

In conclusion, the comprehensive utilization of artificial intelligence is essential for organizations seeking to maintain competitive advantage in the rapidly evolving technological landscape. By leveraging these innovative tools, businesses can optimize their operations and deliver superior outcomes for their stakeholders.
"""

print("\n" + "=" * 70)
print("🤖 ORIGINAL AI-GENERATED TEXT")
print("=" * 70)
print(SAMPLE_AI_TEXT)

# First, analyze the text
print("\n" + "=" * 70)
print("📊 ANALYZING TEXT FOR AI PATTERNS...")
print("=" * 70)

from utils import analyze_text

analysis = analyze_text(SAMPLE_AI_TEXT)
print(f"\n📈 Risk Score: {analysis['risk_score']}/100 ({analysis['risk_level']})")
print(f"📝 Word Count: {analysis['word_count']}")
print(f"🔴 AI Words Found: {analysis['ai_word_count']}")

if analysis['ai_words_found']:
    print("\n   AI Vocabulary Detected:")
    for word, count in sorted(analysis['ai_words_found'].items(), key=lambda x: x[1], reverse=True):
        print(f"   • '{word}': {count}x")

if analysis['ai_phrases_found']:
    print("\n   AI Phrases Detected:")
    for phrase, count in analysis['ai_phrases_found'].items():
        print(f"   • '{phrase}': {count}x")

print(f"\n📊 Sentence Stats:")
print(f"   • Average length: {analysis['sentence_stats']['avg_length']} words")
print(f"   • Burstiness: {analysis['sentence_stats']['burstiness']}% (higher = more human)")
print(f"   • Contractions: {analysis['contraction_count']} ({analysis['contraction_ratio']}%)")

# Now humanize the text
print("\n" + "=" * 70)
print("✨ HUMANIZING TEXT (Balanced Mode - 3 Agents)...")
print("=" * 70)
print("\nThis may take 30-60 seconds...\n")

from crew import humanize_text

try:
    humanized = humanize_text(
        SAMPLE_AI_TEXT,
        mode="balanced",  # Using balanced for faster testing
        verbose=True
    )
    
    print("\n" + "=" * 70)
    print("✅ HUMANIZED RESULT")
    print("=" * 70)
    print(humanized)
    
    # Analyze the humanized text
    print("\n" + "=" * 70)
    print("📊 ANALYZING HUMANIZED TEXT...")
    print("=" * 70)
    
    humanized_analysis = analyze_text(humanized)
    print(f"\n📈 New Risk Score: {humanized_analysis['risk_score']}/100 ({humanized_analysis['risk_level']})")
    print(f"📝 Word Count: {humanized_analysis['word_count']}")
    print(f"🟢 AI Words Found: {humanized_analysis['ai_word_count']}")
    print(f"📊 Burstiness: {humanized_analysis['sentence_stats']['burstiness']}%")
    print(f"✏️ Contractions: {humanized_analysis['contraction_count']}")
    
    # Improvement summary
    print("\n" + "=" * 70)
    print("📈 IMPROVEMENT SUMMARY")
    print("=" * 70)
    print(f"   Risk Score: {analysis['risk_score']} → {humanized_analysis['risk_score']} (↓{analysis['risk_score'] - humanized_analysis['risk_score']} points)")
    print(f"   AI Words: {analysis['ai_word_count']} → {humanized_analysis['ai_word_count']} (↓{analysis['ai_word_count'] - humanized_analysis['ai_word_count']})")
    print(f"   Burstiness: {analysis['sentence_stats']['burstiness']}% → {humanized_analysis['sentence_stats']['burstiness']}%")
    print(f"   Contractions: {analysis['contraction_count']} → {humanized_analysis['contraction_count']} (↑{humanized_analysis['contraction_count'] - analysis['contraction_count']})")
    
    print("\n✅ TEST COMPLETED SUCCESSFULLY!")
    
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")
    import traceback
    traceback.print_exc()
