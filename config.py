"""
Humanize AI - Configuration
Central configuration for the multi-agent text humanization system.
"""

# AI-typical words and their human replacements
AI_VOCABULARY_MAP = {
    # High-frequency AI words
    "delve": ["dig into", "explore", "look at", "examine", "get into"],
    "crucial": ["important", "key", "vital", "essential", "big deal"],
    "landscape": ["world", "scene", "space", "field", "area"],
    "leverage": ["use", "tap into", "take advantage of", "harness", "utilize"],
    "robust": ["solid", "strong", "reliable", "sturdy", "dependable"],
    "utilize": ["use", "employ", "work with"],
    "facilitate": ["help", "make easier", "enable", "support", "aid"],
    "comprehensive": ["complete", "thorough", "full", "extensive", "detailed"],
    "innovative": ["new", "fresh", "creative", "novel", "cutting-edge"],
    "paradigm": ["approach", "way of thinking", "model", "framework"],
    "synergy": ["working together", "teamwork", "collaboration", "combined effort"],
    "optimal": ["best", "ideal", "perfect", "top"],
    "implement": ["do", "put in place", "start", "carry out", "execute"],
    "streamline": ["simplify", "speed up", "make easier", "smooth out"],
    "enhance": ["improve", "boost", "strengthen", "upgrade"],
    "ecosystem": ["environment", "system", "world", "community"],
    "holistic": ["complete", "whole", "full", "overall"],
    "scalable": ["expandable", "flexible", "adaptable", "growable"],
    "seamless": ["smooth", "easy", "effortless", "natural"],
    "empower": ["help", "enable", "support", "give power to"],
    "stakeholder": ["people involved", "interested parties", "participants"],
    "actionable": ["practical", "useful", "doable", "concrete"],
    "bandwidth": ["capacity", "time", "resources", "ability"],
    "circle back": ["follow up", "revisit", "come back to", "discuss later"],
    "deep dive": ["close look", "thorough examination", "detailed analysis"],
    "move the needle": ["make a difference", "have impact", "change things"],
    "low-hanging fruit": ["easy wins", "quick fixes", "simple solutions"],
    "value-add": ["benefit", "advantage", "plus", "bonus"],
    "pivot": ["change direction", "shift", "adapt", "switch"],
    "granular": ["detailed", "specific", "fine", "precise"],
}

# AI-typical phrases to avoid
AI_PHRASES_TO_REPLACE = {
    "It's important to note that": ["Just so you know,", "Here's the thing:", "Worth mentioning:", ""],
    "It's worth mentioning that": ["Also,", "By the way,", "One more thing:", ""],
    "In today's fast-paced world": ["These days,", "Nowadays,", "In our busy lives,"],
    "In conclusion": ["So,", "To wrap up,", "Bottom line:", "All in all,"],
    "Furthermore": ["Plus,", "Also,", "And,", "What's more,"],
    "Additionally": ["Also,", "On top of that,", "Plus,"],
    "Moreover": ["And,", "Plus,", "Also,"],
    "However": ["But,", "That said,", "Still,", "Though,"],
    "Nevertheless": ["Still,", "Even so,", "But,"],
    "Consequently": ["So,", "As a result,", "That's why,"],
    "Therefore": ["So,", "That's why,", "Which means,"],
    "In order to": ["To", "So we can", "For"],
    "Due to the fact that": ["Because", "Since"],
    "At the end of the day": ["Ultimately,", "When it comes down to it,", "In the end,"],
    "It goes without saying": ["Obviously,", "Clearly,", "Of course,"],
    "Needless to say": ["Obviously,", "Clearly,", "Of course,"],
    "In light of": ["Given", "Considering", "Because of"],
    "With regard to": ["About", "On", "Regarding"],
    "In terms of": ["For", "When it comes to", "With"],
    "On the other hand": ["But", "Then again", "Alternatively"],
}

# Human imperfection markers to add naturally
HUMAN_MARKERS = [
    "I think",
    "probably",
    "actually",
    "honestly",
    "basically",
    "kind of",
    "sort of",
    "I mean",
    "you know",
    "right",
    "like",
    "stuff",
    "things",
    "pretty much",
    "more or less",
]

# Sentence starters that feel human
HUMAN_SENTENCE_STARTERS = [
    "Look,",
    "Here's the thing:",
    "Okay, so",
    "Real talk:",
    "So here's what I think:",
    "Let me put it this way:",
    "The way I see it,",
    "Honestly,",
    "Truth is,",
    "Fun fact:",
    "Plot twist:",
    "Not gonna lie,",
]

# Contractions map
CONTRACTIONS = {
    "I am": "I'm",
    "I will": "I'll",
    "I would": "I'd",
    "I have": "I've",
    "you are": "you're",
    "you will": "you'll",
    "you would": "you'd",
    "you have": "you've",
    "he is": "he's",
    "she is": "she's",
    "it is": "it's",
    "we are": "we're",
    "we will": "we'll",
    "we would": "we'd",
    "we have": "we've",
    "they are": "they're",
    "they will": "they'll",
    "they would": "they'd",
    "they have": "they've",
    "that is": "that's",
    "there is": "there's",
    "here is": "here's",
    "what is": "what's",
    "who is": "who's",
    "do not": "don't",
    "does not": "doesn't",
    "did not": "didn't",
    "will not": "won't",
    "would not": "wouldn't",
    "could not": "couldn't",
    "should not": "shouldn't",
    "can not": "can't",
    "cannot": "can't",
    "is not": "isn't",
    "are not": "aren't",
    "was not": "wasn't",
    "were not": "weren't",
    "have not": "haven't",
    "has not": "hasn't",
    "had not": "hadn't",
    "let us": "let's",
}

# Agent configuration
AGENT_CONFIG = {
    "pattern_analyst": {
        "name": "Pattern Analyst",
        "emoji": "🔍",
        "color": "#7c3aed",
        "description": "Identifies AI-typical patterns and red flags"
    },
    "vocabulary_specialist": {
        "name": "Vocabulary Specialist", 
        "emoji": "📚",
        "color": "#00d4aa",
        "description": "Replaces AI words with natural alternatives"
    },
    "style_transformer": {
        "name": "Style Transformer",
        "emoji": "✨",
        "color": "#f472b6",
        "description": "Adds personality and human voice"
    },
    "rhythm_specialist": {
        "name": "Rhythm Specialist",
        "emoji": "🎵",
        "color": "#fbbf24",
        "description": "Optimizes sentence flow and variation"
    },
    "imperfection_specialist": {
        "name": "Imperfection Specialist",
        "emoji": "🎭",
        "color": "#38bdf8",
        "description": "Adds authentic human touches"
    },
    "detection_reviewer": {
        "name": "Detection Reviewer",
        "emoji": "🛡️",
        "color": "#ef4444",
        "description": "Ensures text passes AI detection"
    },
    "quality_guardian": {
        "name": "Quality Guardian",
        "emoji": "⭐",
        "color": "#22c55e",
        "description": "Maintains content quality"
    },
}

# Processing modes
PROCESSING_MODES = {
    "quick": {
        "name": "Quick",
        "agents": 1,
        "description": "Fast single-agent processing",
        "use_case": "Short content, quick edits",
        "time_estimate": "~10 seconds"
    },
    "balanced": {
        "name": "Balanced",
        "agents": 3,
        "description": "Three specialized agents",
        "use_case": "Most content types",
        "time_estimate": "~30 seconds"
    },
    "full": {
        "name": "Full",
        "agents": 7,
        "description": "Complete 7-agent pipeline",
        "use_case": "Important content",
        "time_estimate": "~60 seconds"
    }
}
