# Humanize AI

A powerful **CrewAI-based multi-agent system** that transforms AI-generated text into authentic, human-sounding content that passes AI detection tools.

**Powered by OpenRouter** - Access GPT-4, Claude, Llama, Mistral, and more through one API!

## Features

- **8 Specialized AI Agents** working together
- **3 Processing Modes**: Quick, Balanced, and Full
- **Smart Humanize**: Auto-loops until text passes AI detection
- **AI Detection**: Industry best practices for detecting AI-generated text
- **Beautiful Streamlit UI** with dark theme
- **Multiple AI Models**: GPT-4o, Claude 3.5 Sonnet, Llama 3.1, Mistral, Gemini
- **OpenRouter Integration**: One API key for all models
- **Ollama Support**: Run locally with no API costs

## The Agent Team

| Agent | Role | What It Does |
|-------|------|--------------|
| Pattern Analyst | Detection Specialist | Identifies AI-typical patterns, buzzwords, and structural issues |
| Vocabulary Specialist | Word Choice Expert | Replaces AI vocabulary with natural human alternatives |
| Style Transformer | Voice Stylist | Adds personality, contractions, and authentic voice |
| Rhythm Specialist | Prose Rhythm | Creates natural sentence variation and flow |
| Imperfection Specialist | Authenticity Expert | Adds subtle human touches and imperfections |
| Detection Reviewer | Counter-Detection | Final check to ensure text passes AI detectors |
| Quality Guardian | Quality Assurance | Maintains content quality through transformation |
| AI Detector | Detection Analysis | Analyzes text to determine if AI-generated |

## Quick Start

### 1. Install Dependencies

```bash
cd Humanize-AI
pip install -r requirements.txt
```

### 2. Get OpenRouter API Key

1. Go to [openrouter.ai/keys](https://openrouter.ai/keys)
2. Create a free account
3. Generate an API key

### 3. Set Up Environment (Optional)

Create a `.env` file:

```bash
OPENROUTER_API_KEY=your_openrouter_key_here
MODEL_NAME=openai/gpt-4o
```

Or just enter your key directly in the app!

### 4. Run the Application

```bash
streamlit run app.py
```

## Available Models

| Model | OpenRouter Name |
|-------|-----------------|
| GPT-4o | openai/gpt-4o |
| GPT-4o Mini | openai/gpt-4o-mini |
| Claude 3.5 Sonnet | anthropic/claude-3.5-sonnet |
| Claude 3 Opus | anthropic/claude-3-opus |
| Llama 3.1 70B | meta-llama/llama-3.1-70b-instruct |
| Llama 3.2 3B | meta-llama/llama-3.2-3b-instruct |
| Mistral Large | mistralai/mistral-large |
| Gemini Pro | google/gemini-pro-1.5 |

## Usage

### Streamlit UI

The app has three tabs:

1. **Humanize Text** - Standard single-pass humanization
2. **Detect AI** - Check if text is AI-generated
3. **Smart Humanize** - Auto-loops until text passes AI detection

### Python API

```python
from crew import humanize_text, smart_humanize
from detector import detect_ai

# Quick humanization
result = humanize_text(
    "Your AI-generated text here...",
    mode="balanced",  # "quick", "balanced", or "full"
    model="llama-3.2-3b",
    use_openrouter=True
)

# Smart humanization (loops until passes detection)
result = smart_humanize(
    "Your AI-generated text here...",
    target_score=40,  # Stop when AI score drops below this
    max_iterations=5
)

# Detect AI
analysis = detect_ai("Text to analyze...")
print(f"Score: {analysis['final_score']}/100")
print(f"Verdict: {analysis['verdict']}")
```

### Using the Crew Directly

```python
from crew import HumanizeCrew

crew = HumanizeCrew(model_name="llama-3.2-3b", use_openrouter=True)

# Run full pipeline
result = crew.run_full_pipeline(input_text)

# Run balanced pipeline
result = crew.run_balanced_pipeline(input_text)

# Run quick pipeline
result = crew.run_quick_pipeline(input_text)

# Detect AI
result = crew.detect_ai(input_text)
```

## Processing Modes

### Quick Mode (1 Agent)
- Uses only the Style Transformer agent
- Best for: Short content, quick edits, when speed matters
- Processing time: ~10 seconds

### Balanced Mode (3 Agents)
- Uses: Pattern Analyst, Style Transformer, Detection Reviewer
- Best for: Most use cases, good balance of quality and speed
- Processing time: ~30 seconds

### Full Mode (7 Agents)
- Uses all 7 agents in sequence
- Best for: Important content, when quality is paramount
- Processing time: ~60 seconds

## AI Detection Methods

The detector uses industry best practices:

1. **Parallel Structure Analysis** - Detects repetitive patterns like "X helps. Y helps."
2. **Impersonal Style Detection** - Checks for missing first-person pronouns
3. **Sentence Variation (Burstiness)** - AI text tends to be more uniform
4. **AI Vocabulary Scanning** - Detects words like "crucial", "leverage", "facilitate"
5. **Human Indicators Check** - Looks for contractions, casual expressions
6. **Paragraph Balance Analysis** - AI tends to create uniform paragraphs
7. **AI Fingerprint Detection** - Specific patterns AI commonly uses

## Configuration

Edit `config.py` to customize:

- **AI_VOCABULARY_MAP**: Words to replace and their alternatives
- **AI_PHRASES_TO_REPLACE**: Phrases to avoid and replacements
- **HUMAN_MARKERS**: Authenticity markers to add
- **CONTRACTIONS**: Full forms to contract

## Text Analysis

Use the built-in analysis tools:

```python
from utils import analyze_text, compare_texts

# Analyze single text
analysis = analyze_text(your_text)
print(f"Risk Score: {analysis['risk_score']}/100")
print(f"AI Words Found: {analysis['ai_word_count']}")

# Compare before/after
comparison = compare_texts(original, humanized)
print(f"Risk Reduction: {comparison['improvement']['risk_reduction']} points")
```

## What Gets Changed

### Vocabulary
- "delve" to "dig into", "explore"
- "crucial" to "important", "key"
- "leverage" to "use", "tap into"
- "utilize" to "use"
- "comprehensive" to "complete", "thorough"
- And 30+ more...

### Style
- Adds contractions (don't, won't, it's)
- Includes personal touches and opinions
- Uses rhetorical questions
- Adds colloquial expressions

### Rhythm
- Varies sentence length dramatically
- Uses sentence fragments for emphasis
- Adds em-dashes and parentheticals
- Starts sentences with "And" or "But"

### Authenticity
- Adds uncertainty markers ("I think", "probably")
- Includes mild filler words naturally
- Has opinions instead of being neutral
- Uses casual expressions appropriately

## Project Structure

```
Humanize-AI/
├── app.py              # Streamlit UI (3 tabs)
├── agents.py           # 8 Agent definitions
├── tasks.py            # Task definitions
├── crew.py             # Crew orchestration + Smart Humanize
├── detector.py         # AI Detection engine
├── config.py           # Configuration and word lists
├── utils.py            # Utility functions
├── requirements.txt    # Dependencies
└── README.md           # This file
```

## Important Notes

1. **API Key Required**: You need an OpenRouter API key (free tier available)
2. **Rate Limits**: Full mode makes multiple API calls, watch your rate limits
3. **Quality vs Speed**: Full mode is slower but produces better results
4. **Preserve Meaning**: The system is designed to maintain original meaning

## How It Works

1. **Pattern Analysis**: The Pattern Analyst scans for AI fingerprints
2. **Vocabulary Shift**: AI-typical words are replaced with human alternatives
3. **Style Injection**: Personality and voice are added
4. **Rhythm Optimization**: Sentence lengths are varied for natural flow
5. **Imperfection Addition**: Subtle human touches are added
6. **Detection Review**: Final check against AI detection patterns
7. **Quality Assurance**: Ensuring meaning is preserved

## Smart Humanize Flow

```
INPUT TEXT
    |
    v
DETECT AI --> Score > Target? --YES--> HUMANIZE
    |                                      |
    | NO                                   |
    v                                      v
  DONE! <---------------------------------+
         (Repeats until score < target)
```

## License

MIT License - Use freely!

---

Built with CrewAI and Streamlit
