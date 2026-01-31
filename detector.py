"""
AI Detection Module - Industry Best Practices
Advanced detection of AI-generated text using multiple analysis methods.

Based on research from GPTZero, Originality.ai, and academic papers on
AI text detection.
"""

import re
import math
from collections import Counter
from typing import Dict, List, Tuple
import statistics


class AIDetector:
    """
    Advanced AI text detector using multiple analysis methods.
    
    Detection Methods:
    1. Perplexity Analysis - AI text is more predictable/uniform
    2. Burstiness Analysis - Human text has more variation
    3. Vocabulary Diversity - AI uses more common words
    4. Sentence Pattern Analysis - AI has repetitive structures
    5. AI Fingerprint Detection - Specific AI writing patterns
    6. Stylometric Analysis - Writing style patterns
    """
    
    # AI-typical sentence starters (overused by AI)
    AI_SENTENCE_STARTERS = [
        r"^It is ",
        r"^It's ",
        r"^This is ",
        r"^There are ",
        r"^There is ",
        r"^These ",
        r"^The ",
        r"^In ",
        r"^When ",
        r"^While ",
        r"^Although ",
        r"^However,",
        r"^Furthermore,",
        r"^Additionally,",
        r"^Moreover,",
    ]
    
    # AI-typical transitional patterns
    AI_TRANSITIONS = [
        "in addition", "furthermore", "moreover", "additionally",
        "consequently", "therefore", "thus", "hence",
        "in conclusion", "to summarize", "in summary",
        "it is important to", "it is worth noting", "it should be noted",
        "on the other hand", "in contrast", "conversely",
        "for instance", "for example", "such as",
        "in order to", "due to the fact", "as a result",
        "plays a crucial role", "plays an important role",
        "it is essential", "it is crucial", "it is vital",
    ]
    
    # AI-typical vocabulary (high frequency in AI text)
    AI_VOCABULARY = [
        "crucial", "essential", "vital", "significant", "important",
        "comprehensive", "robust", "innovative", "transformative",
        "leverage", "utilize", "facilitate", "implement", "optimize",
        "enhance", "streamline", "paradigm", "synergy", "holistic",
        "ecosystem", "landscape", "framework", "methodology",
        "furthermore", "moreover", "additionally", "consequently",
        "delve", "multifaceted", "intricate", "nuanced",
        "realm", "foster", "bolster", "underscores", "underpin",
        "pivotal", "paramount", "encompasses", "navigating",
    ]
    
    # Patterns that indicate AI writing
    AI_PATTERNS = [
        r"\. It \w+s ",  # "It verbs" pattern
        r"\. This \w+s ",  # "This verbs" pattern  
        r"\. These \w+ ",  # "These noun" pattern
        r", which \w+s ",  # Relative clause pattern
        r", making it ",  # Common AI connector
        r", allowing ",  # Common AI connector
        r", enabling ",  # Common AI connector
        r", ensuring ",  # Common AI connector
        r"can help ",  # Hedging pattern
        r"may help ",
        r"might help ",
        r"tends to ",
        r"serves as ",
        r"acts as ",
        r"plays a \w+ role",
        r"whether .+ or ",  # Whether X or Y pattern
        r"not only .+ but also",
        r"both .+ and ",
    ]
    
    # Human writing indicators
    HUMAN_INDICATORS = [
        r"\bi'm\b", r"\bi've\b", r"\bi'd\b", r"\bi'll\b",
        r"\bdon't\b", r"\bcan't\b", r"\bwon't\b", r"\bdidn't\b",
        r"\byou're\b", r"\bthey're\b", r"\bwe're\b",
        r"\bkinda\b", r"\bgonna\b", r"\bwanna\b",
        r"\byeah\b", r"\bnope\b", r"\byep\b",
        r"\bhonestly\b", r"\bbasically\b", r"\bactually\b",
        r"\blike,\b",  # Filler word
        r"\bso,\b",  # Casual starter
        r"\banyway\b", r"\banyways\b",
        r"!",  # Exclamation marks
        r"\?$",  # Questions
        r"\.{3}",  # Ellipsis
        r"—",  # Em dash
        r"\blol\b", r"\bomg\b",
    ]
    
    def __init__(self):
        self.results = {}
    
    def analyze(self, text: str) -> Dict:
        """
        Comprehensive AI detection analysis.
        Returns detailed metrics and final verdict.
        """
        # Clean text
        text = text.strip()
        sentences = self._split_sentences(text)
        words = self._tokenize(text)
        
        # Run all analyses
        self.results = {
            "text_stats": self._text_statistics(text, sentences, words),
            "perplexity_score": self._analyze_perplexity(sentences),
            "burstiness_score": self._analyze_burstiness(sentences),
            "vocabulary_analysis": self._analyze_vocabulary(words),
            "pattern_analysis": self._analyze_patterns(text, sentences),
            "sentence_analysis": self._analyze_sentence_structure(sentences),
            "parallel_structure": self._analyze_parallel_structure(text, sentences),
            "impersonal_style": self._analyze_impersonal_style(text),
            "paragraph_balance": self._analyze_paragraph_balance(text),
            "human_indicators": self._find_human_indicators(text),
            "ai_fingerprints": self._find_ai_fingerprints(text),
        }
        
        # Calculate final score
        self.results["final_score"] = self._calculate_final_score()
        self.results["verdict"] = self._get_verdict()
        self.results["confidence"] = self._get_confidence()
        self.results["detailed_report"] = self._generate_report()
        
        return self.results
    
    def _split_sentences(self, text: str) -> List[str]:
        """Split text into sentences."""
        # Handle common abbreviations
        text = re.sub(r'Mr\.', 'Mr', text)
        text = re.sub(r'Mrs\.', 'Mrs', text)
        text = re.sub(r'Dr\.', 'Dr', text)
        text = re.sub(r'etc\.', 'etc', text)
        
        sentences = re.split(r'[.!?]+', text)
        return [s.strip() for s in sentences if s.strip() and len(s.split()) >= 2]
    
    def _tokenize(self, text: str) -> List[str]:
        """Tokenize text into words."""
        words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
        return words
    
    def _text_statistics(self, text: str, sentences: List[str], words: List[str]) -> Dict:
        """Basic text statistics."""
        return {
            "char_count": len(text),
            "word_count": len(words),
            "sentence_count": len(sentences),
            "avg_word_length": sum(len(w) for w in words) / len(words) if words else 0,
            "avg_sentence_length": len(words) / len(sentences) if sentences else 0,
            "paragraph_count": len([p for p in text.split('\n\n') if p.strip()]),
        }
    
    def _analyze_perplexity(self, sentences: List[str]) -> Dict:
        """
        Analyze text perplexity (predictability).
        AI text tends to be more predictable/uniform.
        """
        if not sentences:
            return {"score": 50, "interpretation": "Unable to analyze"}
        
        # Measure word frequency distribution
        all_words = []
        for s in sentences:
            all_words.extend(self._tokenize(s))
        
        if not all_words:
            return {"score": 50, "interpretation": "Unable to analyze"}
        
        # Calculate word frequency entropy
        word_counts = Counter(all_words)
        total = len(all_words)
        unique_ratio = len(word_counts) / total
        
        # Calculate entropy
        entropy = 0
        for count in word_counts.values():
            p = count / total
            entropy -= p * math.log2(p) if p > 0 else 0
        
        # Normalize entropy (higher = more human-like)
        max_entropy = math.log2(len(word_counts)) if word_counts else 1
        normalized_entropy = entropy / max_entropy if max_entropy > 0 else 0
        
        # AI text typically has lower entropy (more predictable)
        # Score: 0-100, higher = more likely AI
        ai_score = (1 - normalized_entropy) * 60 + (1 - unique_ratio) * 40
        
        return {
            "score": min(100, max(0, ai_score)),
            "entropy": round(entropy, 3),
            "unique_word_ratio": round(unique_ratio, 3),
            "interpretation": "High predictability (AI-like)" if ai_score > 60 else 
                           "Moderate predictability" if ai_score > 40 else
                           "Natural variation (Human-like)"
        }
    
    def _analyze_burstiness(self, sentences: List[str]) -> Dict:
        """
        Analyze sentence length burstiness.
        Human text has more variation in sentence length.
        """
        if len(sentences) < 3:
            return {"score": 50, "interpretation": "Too few sentences"}
        
        lengths = [len(s.split()) for s in sentences]
        
        mean_len = statistics.mean(lengths)
        std_dev = statistics.stdev(lengths) if len(lengths) > 1 else 0
        
        # Coefficient of variation (CV)
        cv = (std_dev / mean_len * 100) if mean_len > 0 else 0
        
        # Calculate consecutive difference variance
        diffs = [abs(lengths[i] - lengths[i-1]) for i in range(1, len(lengths))]
        diff_variance = statistics.variance(diffs) if len(diffs) > 1 else 0
        
        # Low burstiness = AI-like (uniform sentences)
        # High burstiness = Human-like (varied sentences)
        # Score: 0-100, higher = more likely AI
        
        if cv < 30:  # Very uniform
            ai_score = 80
        elif cv < 50:  # Moderately uniform
            ai_score = 60
        elif cv < 70:  # Some variation
            ai_score = 40
        else:  # High variation
            ai_score = 20
        
        return {
            "score": ai_score,
            "coefficient_of_variation": round(cv, 2),
            "std_deviation": round(std_dev, 2),
            "mean_length": round(mean_len, 2),
            "min_length": min(lengths),
            "max_length": max(lengths),
            "interpretation": "Uniform (AI-like)" if ai_score > 60 else 
                           "Moderate variation" if ai_score > 40 else
                           "High variation (Human-like)"
        }
    
    def _analyze_vocabulary(self, words: List[str]) -> Dict:
        """Analyze vocabulary patterns for AI indicators."""
        if not words:
            return {"score": 50, "ai_words_found": [], "interpretation": "Unable to analyze"}
        
        # Find AI-typical words
        ai_words_found = []
        for word in self.AI_VOCABULARY:
            count = words.count(word.lower())
            if count > 0:
                ai_words_found.append({"word": word, "count": count})
        
        # Calculate AI vocabulary density
        total_ai_words = sum(item["count"] for item in ai_words_found)
        ai_density = (total_ai_words / len(words)) * 100
        
        # Type-token ratio (vocabulary diversity)
        unique_words = set(words)
        ttr = len(unique_words) / len(words) if words else 0
        
        # Score based on AI vocabulary and diversity
        vocab_score = min(100, ai_density * 15)  # AI word penalty
        diversity_penalty = max(0, (0.5 - ttr) * 50)  # Low diversity penalty
        
        ai_score = min(100, vocab_score + diversity_penalty)
        
        return {
            "score": ai_score,
            "ai_words_found": ai_words_found,
            "ai_word_count": total_ai_words,
            "ai_word_density": round(ai_density, 3),
            "type_token_ratio": round(ttr, 3),
            "unique_words": len(unique_words),
            "interpretation": "Heavy AI vocabulary" if ai_score > 60 else 
                           "Some AI patterns" if ai_score > 30 else
                           "Natural vocabulary"
        }
    
    def _analyze_patterns(self, text: str, sentences: List[str]) -> Dict:
        """Analyze text for AI-typical patterns."""
        pattern_matches = []
        
        # Check for AI patterns
        for pattern in self.AI_PATTERNS:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                pattern_matches.append({
                    "pattern": pattern,
                    "count": len(matches),
                    "examples": matches[:3]
                })
        
        # Check for AI transitions
        transition_count = 0
        transitions_found = []
        for transition in self.AI_TRANSITIONS:
            count = len(re.findall(r'\b' + re.escape(transition) + r'\b', text, re.IGNORECASE))
            if count > 0:
                transition_count += count
                transitions_found.append({"phrase": transition, "count": count})
        
        # Check sentence starters
        starter_matches = 0
        for sentence in sentences:
            for starter in self.AI_SENTENCE_STARTERS:
                if re.match(starter, sentence, re.IGNORECASE):
                    starter_matches += 1
                    break
        
        starter_ratio = starter_matches / len(sentences) if sentences else 0
        
        # Calculate score
        pattern_penalty = len(pattern_matches) * 8
        transition_penalty = transition_count * 5
        starter_penalty = starter_ratio * 30
        
        ai_score = min(100, pattern_penalty + transition_penalty + starter_penalty)
        
        return {
            "score": ai_score,
            "patterns_found": pattern_matches,
            "transitions_found": transitions_found,
            "transition_count": transition_count,
            "repetitive_starters_ratio": round(starter_ratio, 3),
            "interpretation": "Heavy AI patterns" if ai_score > 60 else 
                           "Some AI patterns" if ai_score > 30 else
                           "Natural patterns"
        }
    
    def _analyze_sentence_structure(self, sentences: List[str]) -> Dict:
        """Analyze sentence structure patterns."""
        if len(sentences) < 3:
            return {"score": 50, "interpretation": "Too few sentences"}
        
        # Check for parallel structure (AI tendency)
        first_words = [s.split()[0].lower() if s.split() else "" for s in sentences]
        first_word_counts = Counter(first_words)
        
        # Repeated first words indicate AI
        repetition_ratio = max(first_word_counts.values()) / len(sentences) if sentences else 0
        
        # Check sentence length patterns
        lengths = [len(s.split()) for s in sentences]
        
        # Count very short sentences (fragments - human tendency)
        fragment_count = sum(1 for l in lengths if l <= 4)
        fragment_ratio = fragment_count / len(sentences) if sentences else 0
        
        # Check for questions (human tendency)
        question_count = sum(1 for s in sentences if '?' in s)
        
        # Calculate paragraph balance (AI tends to have balanced paragraphs)
        # This is a simplified check
        
        # Score calculation
        repetition_penalty = repetition_ratio * 50
        fragment_bonus = -fragment_ratio * 20  # Fragments are human
        question_bonus = -min(question_count * 5, 15)  # Questions are human
        
        ai_score = max(0, min(100, 40 + repetition_penalty + fragment_bonus + question_bonus))
        
        return {
            "score": ai_score,
            "first_word_repetition": round(repetition_ratio, 3),
            "fragment_ratio": round(fragment_ratio, 3),
            "question_count": question_count,
            "most_common_starters": first_word_counts.most_common(5),
            "interpretation": "Repetitive structure (AI-like)" if ai_score > 60 else 
                           "Mixed structure" if ai_score > 40 else
                           "Varied structure (Human-like)"
        }
    
    def _find_human_indicators(self, text: str) -> Dict:
        """Find indicators of human writing."""
        indicators_found = []
        
        for pattern in self.HUMAN_INDICATORS:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                indicators_found.append({
                    "pattern": pattern,
                    "count": len(matches)
                })
        
        total_indicators = sum(item["count"] for item in indicators_found)
        
        return {
            "indicators_found": indicators_found,
            "total_count": total_indicators,
            "interpretation": "Strong human voice" if total_indicators > 5 else 
                           "Some human touches" if total_indicators > 2 else
                           "Limited human indicators"
        }
    
    def _find_ai_fingerprints(self, text: str) -> Dict:
        """Find specific AI fingerprints."""
        fingerprints = []
        
        # Check for specific AI tells
        tells = [
            (r"In conclusion,", "Classic AI conclusion starter"),
            (r"It is (important|crucial|essential|vital) to", "AI emphasis pattern"),
            (r"(?:This|It) (?:is|was) (?:a|an) .{10,50} that", "AI explanation pattern"),
            (r"plays a (?:crucial|vital|important|key|significant) role", "AI role pattern"),
            (r"In today's (?:world|society|age|era)", "AI context setter"),
            (r"When it comes to", "AI topic introducer"),
            (r"It is worth (?:noting|mentioning)", "AI hedging"),
            (r"(?:can|could|may|might) (?:help|be|provide)", "AI hedging verbs"),
            (r"Whether .{5,30} or", "AI balanced structure"),
            (r"Not only .{5,30} but also", "AI parallel structure"),
            (r"serves as a", "AI metaphor pattern"),
            (r"acts as a", "AI metaphor pattern"),
            (r"(?:These|This|It) (?:helps?|allows?|enables?)", "AI benefit pattern"),
        ]
        
        for pattern, description in tells:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                fingerprints.append({
                    "pattern": description,
                    "count": len(matches),
                    "examples": matches[:2] if isinstance(matches[0], str) else [m[0] if isinstance(m, tuple) else m for m in matches[:2]]
                })
        
        total_fingerprints = sum(item["count"] for item in fingerprints)
        
        return {
            "fingerprints": fingerprints,
            "total_count": total_fingerprints,
            "severity": "High" if total_fingerprints > 5 else 
                       "Medium" if total_fingerprints > 2 else "Low"
        }
    
    def _analyze_parallel_structure(self, text: str, sentences: List[str]) -> Dict:
        """
        Detect parallel/repetitive sentence structures - a major AI tell.
        AI loves patterns like "X helps. Y helps. Z helps."
        """
        if len(sentences) < 5:
            return {"score": 30, "interpretation": "Too few sentences"}
        
        # Extract last word of each sentence
        last_words = []
        for s in sentences:
            words = s.split()
            if words:
                last_words.append(words[-1].lower().rstrip('.,!?'))
        
        # Count repeated last words (like "helps", "matters", etc.)
        last_word_counts = Counter(last_words)
        repeated_last_words = {w: c for w, c in last_word_counts.items() if c >= 2}
        repeated_last_word_total = sum(repeated_last_words.values())
        last_word_repetition = repeated_last_word_total / len(sentences) if sentences else 0
        
        # Check for "X verb." patterns - very common in ChatGPT
        # Pattern: 2-5 word sentence ending in verb+s
        short_verb_sentences = []
        for s in sentences:
            words = s.split()
            if 2 <= len(words) <= 5:
                last_word = words[-1].rstrip('.,!?').lower()
                if last_word.endswith('s') and len(last_word) > 2:
                    short_verb_sentences.append(last_word)
        
        short_verb_ratio = len(short_verb_sentences) / len(sentences) if sentences else 0
        
        # Check for repeated sentence templates
        when_pattern = sum(1 for s in sentences if s.lower().startswith('when '))
        maybe_pattern = sum(1 for s in sentences if s.lower().startswith('maybe '))
        
        template_count = when_pattern + maybe_pattern
        template_ratio = template_count / len(sentences) if sentences else 0
        
        # Check for consecutive short sentences (ChatGPT list style)
        fragment_sequences = 0
        consecutive_short = 0
        for s in sentences:
            if len(s.split()) <= 5:
                consecutive_short += 1
                if consecutive_short >= 3:
                    fragment_sequences += 1
            else:
                consecutive_short = 0
        
        # Check for sentences that follow same structure
        # "X verb. Y verb. Z verb." where verb repeats
        verb_repeat_score = 0
        for word, count in repeated_last_words.items():
            if count >= 3:  # Same word at end 3+ times
                verb_repeat_score += 25
            elif count >= 2:
                verb_repeat_score += 10
        
        # Score calculation - high parallel structure = AI
        score = 0
        score += last_word_repetition * 50  # Repeated endings
        score += short_verb_ratio * 40  # Short verb sentences
        score += template_ratio * 40  # Template patterns
        score += min(fragment_sequences * 8, 30)  # Fragment sequences
        score += min(verb_repeat_score, 40)  # Repeated verbs at end
        
        return {
            "score": min(100, score),
            "last_word_repetition": round(last_word_repetition, 3),
            "repeated_endings": repeated_last_words,
            "short_verb_ratio": round(short_verb_ratio, 3),
            "template_patterns": template_count,
            "fragment_sequences": fragment_sequences,
            "interpretation": "Heavy parallel structure (AI)" if score > 50 else
                           "Some repetition" if score > 25 else
                           "Natural variation"
        }
    
    def _analyze_impersonal_style(self, text: str) -> Dict:
        """
        Detect impersonal/clinical writing style typical of AI.
        Human writing usually has more personal elements.
        """
        word_count = len(text.split())
        
        # Check for first-person pronouns
        first_person = len(re.findall(r'\b(I|me|my|mine|myself|we|us|our|ours)\b', text, re.IGNORECASE))
        first_person_ratio = first_person / word_count * 100 if word_count else 0
        
        # Check for second-person (engaging the reader)
        second_person = len(re.findall(r'\b(you|your|yours|yourself)\b', text, re.IGNORECASE))
        second_person_ratio = second_person / word_count * 100 if word_count else 0
        
        # Check for specific/concrete examples vs generic statements
        # Generic patterns AI uses
        generic_patterns = [
            r'\b(?:people|everyone|most people|many people|some people)\b',
            r'\b(?:things|something|everything|nothing)\b',
            r'\b(?:often|sometimes|usually|generally|typically)\b',
            r'\b(?:can be|may be|might be|could be)\b',
        ]
        generic_count = sum(len(re.findall(p, text, re.IGNORECASE)) for p in generic_patterns)
        generic_ratio = generic_count / word_count * 100 if word_count else 0
        
        # Check for emotional/personal words
        personal_words = len(re.findall(
            r'\b(love|hate|feel|felt|think|thought|believe|wish|hope|fear|'
            r'excited|worried|happy|sad|angry|frustrated|amazing|terrible)\b',
            text, re.IGNORECASE
        ))
        personal_ratio = personal_words / word_count * 100 if word_count else 0
        
        # Check for anecdotes/specific examples (human tells)
        specific_markers = len(re.findall(
            r'\b(remember when|one time|last week|yesterday|my friend|'
            r'for example,|like when|I once|personally)\b',
            text, re.IGNORECASE
        ))
        
        # Check for hedging that AI uses
        ai_hedging = len(re.findall(
            r'\b(tends to|often|can help|may help|might help|helps to)\b',
            text, re.IGNORECASE
        ))
        
        # Score: impersonal = AI-like
        score = 0
        if first_person_ratio < 0.5:
            score += 30  # No first person = AI
        if second_person_ratio < 0.5:
            score += 15
        if generic_ratio > 1.5:
            score += 20  # Generic statements
        if personal_ratio < 1:
            score += 15  # No emotional language
        if specific_markers == 0:
            score += 10  # No specific examples
        if ai_hedging > 2:
            score += 15  # AI hedging patterns
        
        return {
            "score": min(100, score),
            "first_person_ratio": round(first_person_ratio, 2),
            "second_person_ratio": round(second_person_ratio, 2),
            "generic_ratio": round(generic_ratio, 2),
            "personal_emotion_ratio": round(personal_ratio, 2),
            "ai_hedging_count": ai_hedging,
            "specific_examples": specific_markers,
            "interpretation": "Impersonal/Clinical (AI)" if score > 60 else
                           "Somewhat detached" if score > 35 else
                           "Personal voice present"
        }
    
    def _analyze_paragraph_balance(self, text: str) -> Dict:
        """
        Analyze paragraph structure balance.
        AI tends to create perfectly balanced paragraphs.
        """
        paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
        
        if len(paragraphs) < 3:
            paragraphs = [p.strip() for p in text.split('\n') if p.strip()]
        
        if len(paragraphs) < 3:
            return {"score": 30, "interpretation": "Too few paragraphs"}
        
        # Calculate paragraph lengths
        lengths = [len(p.split()) for p in paragraphs]
        
        mean_len = statistics.mean(lengths)
        std_dev = statistics.stdev(lengths) if len(lengths) > 1 else 0
        cv = (std_dev / mean_len * 100) if mean_len > 0 else 0
        
        # Very uniform paragraphs = AI
        # Check if all paragraphs are similar length
        length_range = max(lengths) - min(lengths)
        range_ratio = length_range / mean_len if mean_len > 0 else 0
        
        # AI tends to have CV < 30% for paragraphs
        if cv < 20:
            score = 70
        elif cv < 35:
            score = 50
        elif cv < 50:
            score = 30
        else:
            score = 15
        
        return {
            "score": score,
            "paragraph_count": len(paragraphs),
            "coefficient_of_variation": round(cv, 2),
            "mean_length": round(mean_len, 1),
            "length_range": length_range,
            "interpretation": "Uniform paragraphs (AI)" if score > 50 else
                           "Some variation" if score > 30 else
                           "Natural variation"
        }
    
    def _calculate_final_score(self) -> float:
        """Calculate weighted final AI probability score."""
        weights = {
            "perplexity": 0.08,
            "burstiness": 0.10,
            "vocabulary": 0.10,
            "patterns": 0.10,
            "sentence_structure": 0.08,
            "parallel_structure": 0.20,  # Critical for ChatGPT detection
            "impersonal_style": 0.20,    # Critical - AI lacks personal voice
            "paragraph_balance": 0.08,
        }
        
        score = 0
        score += self.results["perplexity_score"]["score"] * weights["perplexity"]
        score += self.results["burstiness_score"]["score"] * weights["burstiness"]
        score += self.results["vocabulary_analysis"]["score"] * weights["vocabulary"]
        score += self.results["pattern_analysis"]["score"] * weights["patterns"]
        score += self.results["sentence_analysis"]["score"] * weights["sentence_structure"]
        score += self.results["parallel_structure"]["score"] * weights["parallel_structure"]
        score += self.results["impersonal_style"]["score"] * weights["impersonal_style"]
        score += self.results["paragraph_balance"]["score"] * weights["paragraph_balance"]
        
        # Boost score if multiple strong AI indicators present
        strong_indicators = 0
        if self.results["parallel_structure"]["score"] > 60:
            strong_indicators += 1
        if self.results["impersonal_style"]["score"] > 60:
            strong_indicators += 1
        if self.results["human_indicators"]["total_count"] == 0:
            strong_indicators += 1
        if self.results["burstiness_score"]["score"] > 50:
            strong_indicators += 1
            
        # Multiple strong indicators = definitely AI
        if strong_indicators >= 3:
            score += 15
        elif strong_indicators >= 2:
            score += 8
        
        # Human indicators reduce the score
        human_bonus = min(self.results["human_indicators"]["total_count"] * 5, 30)
        score -= human_bonus
        
        # AI fingerprints increase the score
        ai_penalty = self.results["ai_fingerprints"]["total_count"] * 5
        score += ai_penalty
        
        return max(0, min(100, score))
    
    def _get_verdict(self) -> str:
        """Get final verdict based on score."""
        score = self.results["final_score"]
        
        if score >= 75:
            return "HIGHLY LIKELY AI-GENERATED"
        elif score >= 55:
            return "LIKELY AI-GENERATED"
        elif score >= 45:
            return "POSSIBLY AI-GENERATED"
        elif score >= 30:
            return "POSSIBLY HUMAN-WRITTEN"
        else:
            return "LIKELY HUMAN-WRITTEN"
    
    def _get_confidence(self) -> str:
        """Get confidence level."""
        score = self.results["final_score"]
        
        if score >= 80 or score <= 20:
            return "High"
        elif score >= 65 or score <= 35:
            return "Medium"
        else:
            return "Low"
    
    def _generate_report(self) -> str:
        """Generate human-readable report."""
        score = self.results["final_score"]
        verdict = self.results["verdict"]
        
        report = []
        report.append(f"AI Detection Score: {score:.1f}/100")
        report.append(f"Verdict: {verdict}")
        report.append(f"Confidence: {self.results['confidence']}")
        report.append("")
        report.append("Key Findings:")
        
        # Add key findings
        if self.results["vocabulary_analysis"]["ai_word_count"] > 0:
            report.append(f"  • Found {self.results['vocabulary_analysis']['ai_word_count']} AI-typical words")
        
        if self.results["pattern_analysis"]["transition_count"] > 0:
            report.append(f"  • Found {self.results['pattern_analysis']['transition_count']} AI transition phrases")
        
        if self.results["ai_fingerprints"]["total_count"] > 0:
            report.append(f"  • Found {self.results['ai_fingerprints']['total_count']} AI fingerprint patterns")
        
        burstiness = self.results["burstiness_score"].get("coefficient_of_variation", 0)
        report.append(f"  • Sentence variation: {burstiness:.1f}% (higher = more human)")
        
        if self.results["human_indicators"]["total_count"] > 0:
            report.append(f"  • Found {self.results['human_indicators']['total_count']} human writing indicators")
        
        return "\n".join(report)


def detect_ai(text: str) -> Dict:
    """
    Convenience function to detect AI-generated text.
    
    Returns:
        Dict with score (0-100), verdict, confidence, and detailed analysis
    """
    detector = AIDetector()
    return detector.analyze(text)


def print_detection_report(text: str):
    """Print a formatted detection report."""
    results = detect_ai(text)
    
    print("=" * 70)
    print("🔍 AI DETECTION ANALYSIS (Industry Best Practices)")
    print("=" * 70)
    
    score = results["final_score"]
    verdict = results["verdict"]
    confidence = results["confidence"]
    
    # Color-coded verdict
    if score >= 55:
        emoji = "🔴"
    elif score >= 45:
        emoji = "🟡"
    else:
        emoji = "🟢"
    
    print(f"""
{emoji} FINAL SCORE: {score:.1f}/100
📋 VERDICT: {verdict}
🎯 CONFIDENCE: {confidence}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 DETAILED ANALYSIS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")
    
    # Perplexity
    p = results["perplexity_score"]
    print(f"1. PERPLEXITY (Predictability): {p['score']:.0f}/100")
    print(f"   → {p['interpretation']}")
    print(f"   Unique word ratio: {p['unique_word_ratio']:.2%}")
    print()
    
    # Burstiness
    b = results["burstiness_score"]
    print(f"2. BURSTINESS (Sentence Variation): {b['score']:.0f}/100")
    print(f"   → {b['interpretation']}")
    print(f"   Coefficient of variation: {b['coefficient_of_variation']:.1f}%")
    print(f"   Sentence length range: {b['min_length']}-{b['max_length']} words")
    print()
    
    # Vocabulary
    v = results["vocabulary_analysis"]
    print(f"3. VOCABULARY ANALYSIS: {v['score']:.0f}/100")
    print(f"   → {v['interpretation']}")
    if v["ai_words_found"]:
        print(f"   AI words found: {', '.join([w['word'] for w in v['ai_words_found'][:5]])}")
    print(f"   Vocabulary diversity: {v['type_token_ratio']:.2%}")
    print()
    
    # Patterns
    pa = results["pattern_analysis"]
    print(f"4. PATTERN ANALYSIS: {pa['score']:.0f}/100")
    print(f"   → {pa['interpretation']}")
    print(f"   AI transitions found: {pa['transition_count']}")
    print(f"   Repetitive starters: {pa['repetitive_starters_ratio']:.1%}")
    print()
    
    # Sentence Structure
    s = results["sentence_analysis"]
    print(f"5. SENTENCE STRUCTURE: {s['score']:.0f}/100")
    print(f"   → {s['interpretation']}")
    print(f"   First word repetition: {s['first_word_repetition']:.1%}")
    print(f"   Fragment ratio: {s['fragment_ratio']:.1%}")
    print()
    
    # Parallel Structure (NEW)
    ps = results["parallel_structure"]
    print(f"6. PARALLEL STRUCTURE: {ps['score']:.0f}/100")
    print(f"   → {ps['interpretation']}")
    print(f"   Last word repetition: {ps['last_word_repetition']:.1%}")
    print(f"   Short verb sentences: {ps['short_verb_ratio']:.1%}")
    if ps.get('repeated_endings'):
        print(f"   Repeated endings: {dict(list(ps['repeated_endings'].items())[:3])}")
    print()
    
    # Impersonal Style (NEW)
    ist = results["impersonal_style"]
    print(f"7. WRITING STYLE: {ist['score']:.0f}/100")
    print(f"   → {ist['interpretation']}")
    print(f"   First-person usage: {ist['first_person_ratio']:.1f}%")
    print(f"   Generic statements: {ist['generic_ratio']:.1f}%")
    print()
    
    # Paragraph Balance (NEW)
    pb = results["paragraph_balance"]
    print(f"8. PARAGRAPH BALANCE: {pb['score']:.0f}/100")
    print(f"   → {pb['interpretation']}")
    print(f"   Paragraph CV: {pb['coefficient_of_variation']:.1f}%")
    print()
    
    # AI Fingerprints
    af = results["ai_fingerprints"]
    print(f"9. AI FINGERPRINTS: Severity {af['severity']}")
    if af["fingerprints"]:
        print("   Patterns detected:")
        for fp in af["fingerprints"][:5]:
            print(f"   • {fp['pattern']} ({fp['count']}x)")
    else:
        print("   No specific AI fingerprints detected")
    print()
    
    # Human Indicators
    h = results["human_indicators"]
    print(f"10. HUMAN INDICATORS: {h['total_count']} found")
    print(f"   → {h['interpretation']}")
    if h["indicators_found"]:
        print(f"   Examples: {', '.join([i['pattern'].replace('\\b', '') for i in h['indicators_found'][:3]])}")
    print()
    
    print("=" * 70)
    print(f"📝 CONCLUSION: {verdict}")
    print("=" * 70)
    
    return results


if __name__ == "__main__":
    # Test with the ChatGPT text
    test_text = """Irritation sneaks up on people. One small thing goes wrong, then another, and suddenly patience runs out. A slow internet connection. A missed call. Someone repeating the same mistake. These moments feel small, yet they pile up fast.

Irritation often comes from feeling stuck or unheard. Plans fail. Time gets wasted. Control slips away. The mind reacts before logic steps in. Breathing changes. Muscles tense. Thoughts turn sharp. The body enters defense mode.

Most people experience irritation daily. Work pressure, noise, traffic, screens, and lack of rest push limits. When sleep drops, tolerance drops with it. When hunger hits, even simple problems feel heavy.

Ignored irritation grows. It leaks into tone of voice. It affects choices. It strains relationships. Many arguments start from unspoken irritation, not real conflict.

The body gives warnings. Tight shoulders. Clenched teeth. A restless feeling. These signs matter. They ask for a pause.

A short break helps. Slow breathing helps. Naming the problem helps. Stepping away from the trigger helps. These small actions reset the nervous system.

Irritation also teaches. It shows boundaries. It points to what needs change. Maybe the schedule feels packed. Maybe the noise feels constant. Maybe expectations stay unclear.

When irritation gets attention, it loses power. When ignored, it turns into anger or burnout.

Listening early keeps balance. Responding early keeps peace."""
    
    print_detection_report(test_text)
