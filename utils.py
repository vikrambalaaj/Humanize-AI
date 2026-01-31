"""
Humanize AI - Utility Functions
Helper functions for text analysis and transformation.
"""

import re
from typing import List, Tuple, Dict
from config import AI_VOCABULARY_MAP, AI_PHRASES_TO_REPLACE, CONTRACTIONS


def count_ai_words(text: str) -> Dict[str, int]:
    """Count occurrences of AI-typical words in text."""
    text_lower = text.lower()
    counts = {}
    
    for ai_word in AI_VOCABULARY_MAP.keys():
        pattern = r'\b' + re.escape(ai_word) + r'\b'
        matches = re.findall(pattern, text_lower, re.IGNORECASE)
        if matches:
            counts[ai_word] = len(matches)
    
    return counts


def count_ai_phrases(text: str) -> Dict[str, int]:
    """Count occurrences of AI-typical phrases in text."""
    counts = {}
    
    for phrase in AI_PHRASES_TO_REPLACE.keys():
        pattern = re.escape(phrase)
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            counts[phrase] = len(matches)
    
    return counts


def calculate_sentence_stats(text: str) -> Dict[str, float]:
    """Calculate sentence-level statistics."""
    # Split into sentences
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if not sentences:
        return {"avg_length": 0, "variance": 0, "burstiness": 0}
    
    # Calculate word counts per sentence
    word_counts = [len(s.split()) for s in sentences]
    
    avg_length = sum(word_counts) / len(word_counts)
    
    # Calculate variance
    variance = sum((wc - avg_length) ** 2 for wc in word_counts) / len(word_counts)
    
    # Burstiness: coefficient of variation (higher = more human-like)
    std_dev = variance ** 0.5
    burstiness = (std_dev / avg_length * 100) if avg_length > 0 else 0
    
    return {
        "avg_length": round(avg_length, 1),
        "variance": round(variance, 1),
        "burstiness": round(burstiness, 1),
        "sentence_count": len(sentences),
        "min_length": min(word_counts),
        "max_length": max(word_counts)
    }


def count_contractions(text: str) -> int:
    """Count contractions in text."""
    contraction_patterns = [
        r"\b\w+'t\b",  # don't, won't, etc.
        r"\b\w+'s\b",  # it's, that's, etc.
        r"\b\w+'re\b",  # they're, we're, etc.
        r"\b\w+'ll\b",  # I'll, you'll, etc.
        r"\b\w+'ve\b",  # I've, they've, etc.
        r"\b\w+'d\b",  # I'd, they'd, etc.
        r"\b\w+'m\b",  # I'm
    ]
    
    total = 0
    for pattern in contraction_patterns:
        total += len(re.findall(pattern, text, re.IGNORECASE))
    
    return total


def analyze_text(text: str) -> Dict:
    """
    Comprehensive text analysis for AI detection risk.
    Returns a detailed analysis report.
    """
    word_count = len(text.split())
    
    # AI word analysis
    ai_words = count_ai_words(text)
    ai_word_count = sum(ai_words.values())
    
    # AI phrase analysis
    ai_phrases = count_ai_phrases(text)
    ai_phrase_count = sum(ai_phrases.values())
    
    # Sentence statistics
    sentence_stats = calculate_sentence_stats(text)
    
    # Contraction count
    contractions = count_contractions(text)
    contraction_ratio = (contractions / word_count * 100) if word_count > 0 else 0
    
    # Calculate risk score (0-100, higher = more AI-like)
    risk_factors = []
    
    # AI word density
    ai_word_density = (ai_word_count / word_count * 100) if word_count > 0 else 0
    risk_factors.append(min(ai_word_density * 10, 30))  # Max 30 points
    
    # AI phrase count
    risk_factors.append(min(ai_phrase_count * 5, 20))  # Max 20 points
    
    # Low burstiness (uniform sentences = AI-like)
    if sentence_stats["burstiness"] < 30:
        risk_factors.append(25)
    elif sentence_stats["burstiness"] < 50:
        risk_factors.append(10)
    else:
        risk_factors.append(0)
    
    # Low contraction ratio
    if contraction_ratio < 1:
        risk_factors.append(15)
    elif contraction_ratio < 3:
        risk_factors.append(5)
    else:
        risk_factors.append(0)
    
    # Very uniform sentence length
    if sentence_stats["variance"] < 20:
        risk_factors.append(10)
    
    risk_score = min(sum(risk_factors), 100)
    
    return {
        "word_count": word_count,
        "ai_words_found": ai_words,
        "ai_word_count": ai_word_count,
        "ai_phrases_found": ai_phrases,
        "ai_phrase_count": ai_phrase_count,
        "sentence_stats": sentence_stats,
        "contraction_count": contractions,
        "contraction_ratio": round(contraction_ratio, 2),
        "risk_score": risk_score,
        "risk_level": "High" if risk_score > 60 else "Medium" if risk_score > 30 else "Low"
    }


def quick_humanize(text: str) -> str:
    """
    Quick rule-based humanization without AI.
    Useful for preprocessing or fallback.
    """
    result = text
    
    # Replace AI words with first alternative
    for ai_word, replacements in AI_VOCABULARY_MAP.items():
        pattern = r'\b' + re.escape(ai_word) + r'\b'
        result = re.sub(pattern, replacements[0], result, flags=re.IGNORECASE)
    
    # Replace AI phrases with first alternative (handle trailing commas)
    for phrase, replacements in AI_PHRASES_TO_REPLACE.items():
        if replacements[0]:  # Some have empty string as option
            # Match phrase with optional trailing comma/space
            pattern = re.escape(phrase) + r',?\s*'
            replacement = replacements[0] + ' ' if not replacements[0].endswith(',') else replacements[0] + ' '
            result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
    
    # Add contractions
    for full, contracted in CONTRACTIONS.items():
        pattern = r'\b' + re.escape(full) + r'\b'
        result = re.sub(pattern, contracted, result, flags=re.IGNORECASE)
    
    # Clean up double spaces and punctuation issues
    result = re.sub(r',\s*,', ',', result)  # Fix double commas
    result = re.sub(r'\s+', ' ', result)  # Fix multiple spaces
    result = re.sub(r'\s+([.,!?])', r'\1', result)  # Remove space before punctuation
    
    return result


def compare_texts(original: str, humanized: str) -> Dict:
    """Compare original and humanized text."""
    original_analysis = analyze_text(original)
    humanized_analysis = analyze_text(humanized)
    
    return {
        "original": original_analysis,
        "humanized": humanized_analysis,
        "improvement": {
            "risk_reduction": original_analysis["risk_score"] - humanized_analysis["risk_score"],
            "ai_words_removed": original_analysis["ai_word_count"] - humanized_analysis["ai_word_count"],
            "ai_phrases_removed": original_analysis["ai_phrase_count"] - humanized_analysis["ai_phrase_count"],
            "burstiness_change": humanized_analysis["sentence_stats"]["burstiness"] - original_analysis["sentence_stats"]["burstiness"],
            "contraction_change": humanized_analysis["contraction_count"] - original_analysis["contraction_count"]
        }
    }


if __name__ == "__main__":
    # Test the analysis
    sample = """
    Artificial intelligence is revolutionizing the landscape of modern technology. 
    It is crucial to understand that AI leverages sophisticated algorithms to 
    facilitate comprehensive data analysis. Furthermore, these robust systems 
    utilize machine learning paradigms to deliver optimal results.
    """
    
    print("=" * 60)
    print("TEXT ANALYSIS")
    print("=" * 60)
    
    analysis = analyze_text(sample)
    
    print(f"\nWord Count: {analysis['word_count']}")
    print(f"Risk Score: {analysis['risk_score']}/100 ({analysis['risk_level']})")
    print(f"\nAI Words Found: {analysis['ai_word_count']}")
    for word, count in analysis['ai_words_found'].items():
        print(f"  - '{word}': {count}x")
    
    print(f"\nAI Phrases Found: {analysis['ai_phrase_count']}")
    for phrase, count in analysis['ai_phrases_found'].items():
        print(f"  - '{phrase}': {count}x")
    
    print(f"\nSentence Stats:")
    for key, value in analysis['sentence_stats'].items():
        print(f"  - {key}: {value}")
    
    print(f"\nContractions: {analysis['contraction_count']} ({analysis['contraction_ratio']}%)")
