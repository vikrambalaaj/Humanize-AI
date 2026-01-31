"""
Humanize AI - Multi-Agent System
Task Definitions for the Humanization Pipeline

Each task represents a step in the text transformation process,
designed to progressively humanize AI-generated content.
"""

from crewai import Task
from textwrap import dedent


def create_analysis_task(agent, input_text: str) -> Task:
    """
    Task 1: Analyze input text for AI patterns
    """
    return Task(
        description=dedent(f"""
            Analyze the following text for AI-generated patterns and red flags:
            
            ---TEXT TO ANALYZE---
            {input_text}
            ---END TEXT---
            
            Provide a detailed analysis including:
            1. Specific AI-typical phrases found (list them with line references)
            2. Structural patterns that seem robotic
            3. Vocabulary that screams "AI wrote this"
            4. Sentence structure uniformity score (1-10, 10 being most uniform/AI-like)
            5. Overall AI probability estimate
            
            Be thorough—catch everything that could trigger AI detection.
        """),
        expected_output=dedent("""
            A comprehensive analysis report with:
            - List of flagged phrases and patterns
            - Specific recommendations for each issue
            - Priority ranking of what needs to change most
        """),
        agent=agent
    )


def create_vocabulary_task(agent, context_tasks: list) -> Task:
    """
    Task 2: Transform vocabulary to human-natural choices
    """
    return Task(
        description=dedent("""
            Based on the pattern analysis, transform the vocabulary in the text:
            
            1. Replace all AI-typical words identified with natural alternatives
            2. Vary word choices—don't repeat the same words too often
            3. Use more conversational synonyms where appropriate
            4. Keep technical terms where necessary for accuracy
            
            Rewrite the ENTIRE text with improved vocabulary while maintaining meaning.
        """),
        expected_output=dedent("""
            The complete rewritten text with vocabulary transformed.
            Include brief notes on major word changes made.
        """),
        agent=agent,
        context=context_tasks
    )


def create_style_task(agent, context_tasks: list) -> Task:
    """
    Task 3: Inject human voice and personality
    """
    return Task(
        description=dedent("""
            Transform the text to have authentic human voice:
            
            1. Add contractions throughout (I'm, don't, won't, it's, that's)
            2. Include personal touches and opinions where appropriate
            3. Add colloquial expressions naturally
            4. Use rhetorical questions occasionally
            5. Include relatable analogies or examples
            6. Vary formality—not everything needs to be perfectly professional
            7. Add some personality and flair
            
            Make it sound like a knowledgeable human who's passionate about the topic,
            not a formal encyclopedia entry.
        """),
        expected_output=dedent("""
            The complete rewritten text with human voice and personality.
            The text should feel warm, engaging, and authentically human.
        """),
        agent=agent,
        context=context_tasks
    )


def create_rhythm_task(agent, context_tasks: list) -> Task:
    """
    Task 4: Optimize prose rhythm and flow
    """
    return Task(
        description=dedent("""
            Optimize the rhythm and flow of the text:
            
            1. Vary sentence lengths dramatically:
               - Include some punchy short sentences. Like this.
               - Include some longer, more elaborate sentences that explore ideas fully
            2. Use sentence fragments for emphasis occasionally
            3. Start some sentences with "And" or "But"
            4. Add em-dashes for asides—like this one—naturally
            5. Use parenthetical comments (when they add value)
            6. Create natural paragraph breaks
            7. Consider a one-sentence paragraph for impact
            
            Read it aloud in your mind—it should have a natural, varied cadence.
        """),
        expected_output=dedent("""
            The complete rewritten text with optimized rhythm.
            Sentence lengths should vary significantly throughout.
        """),
        agent=agent,
        context=context_tasks
    )


def create_imperfection_task(agent, context_tasks: list) -> Task:
    """
    Task 5: Add subtle human authenticity markers
    """
    return Task(
        description=dedent("""
            Add subtle human touches that make the text feel authentically human:
            
            1. Include some uncertainty markers where natural ("I think", "probably")
            2. Add occasional filler words sparingly ("actually", "honestly", "basically")
            3. Have opinions—don't be endlessly neutral
            4. Include a thought tangent if it adds value
            5. Use "stuff" or "things" once or twice instead of being overly specific
            6. Add mild informal touches
            
            CRITICAL: Don't make the text worse or introduce actual errors.
            The goal is authentic human voice, not sloppy writing.
            Keep it smart and thoughtful—just human.
        """),
        expected_output=dedent("""
            The complete text with authentic human touches added.
            It should feel like a thoughtful human wrote it.
        """),
        agent=agent,
        context=context_tasks
    )


def create_detection_review_task(agent, context_tasks: list) -> Task:
    """
    Task 6: Final AI detection review
    """
    return Task(
        description=dedent("""
            Perform a final review for AI detection vulnerability:
            
            1. Check for any remaining AI-typical phrases or patterns
            2. Verify sentence length variation is high (burstiness)
            3. Ensure vocabulary is varied and natural
            4. Check that the text has personality and voice
            5. Verify no structural patterns remain
            
            If ANY issues remain, FIX THEM directly in your output.
            
            CRITICAL: Output ONLY the final cleaned text.
            Do NOT include analysis, notes, confidence scores, or commentary.
            Just the pure humanized text.
        """),
        expected_output="ONLY the final humanized text with no additional commentary.",
        agent=agent,
        context=context_tasks
    )


def create_quality_task(agent, original_text: str, context_tasks: list) -> Task:
    """
    Task 7: Final quality assurance
    """
    return Task(
        description=dedent(f"""
            Perform final quality assurance on the humanized text:
            
            ORIGINAL TEXT FOR REFERENCE:
            ---
            {original_text}
            ---
            
            CHECK:
            1. Original meaning is fully preserved
            2. No factual information was lost or distorted
            3. The text achieves its original purpose
            4. Grammar is correct (intentional informality is fine)
            5. The text is clear and readable
            6. It sounds like an intelligent human wrote it
            
            Make any final adjustments needed for quality.
            
            CRITICAL: Output ONLY the final humanized text.
            Do NOT include any notes, analysis, or commentary.
            Just the clean, polished text ready to use.
        """),
        expected_output="ONLY the final humanized text with no additional commentary.",
        agent=agent,
        context=context_tasks
    )


def create_ai_detection_task(agent, input_text: str) -> Task:
    """
    Task for AI detection analysis
    """
    return Task(
        description=dedent(f"""
            Analyze the following text to determine if it's AI-generated or human-written:
            
            ---TEXT TO ANALYZE---
            {input_text}
            ---END TEXT---
            
            Perform a comprehensive analysis checking for:
            
            1. PARALLEL STRUCTURE:
               - Count sentences ending with the same word
               - Look for "X helps. Y helps. Z helps." patterns
               - Check for repetitive sentence templates
            
            2. PERSONAL VOICE:
               - Count first-person pronouns (I, me, my, we)
               - Check for second-person engagement (you, your)
               - Look for personal anecdotes or specific examples
            
            3. HUMAN MARKERS:
               - Contractions (don't, won't, it's, that's)
               - Casual expressions (actually, honestly, basically)
               - Emotional language, opinions, personality
            
            4. SENTENCE PATTERNS:
               - Measure sentence length variation
               - Check for fragment sequences
               - Look for questions and exclamations
            
            5. AI TELLS:
               - Generic statements ("Most people", "It is important")
               - Hedging language ("can help", "may help", "tends to")
               - Clinical/detached tone throughout
               - Perfect topic transitions (too smooth)
            
            Provide:
            - AI Probability Score (0-100, 100 = definitely AI)
            - Verdict: HUMAN, LIKELY HUMAN, UNCERTAIN, LIKELY AI, or AI
            - Top 5 reasons for your verdict
            - Specific examples from the text
        """),
        expected_output=dedent("""
            A comprehensive AI detection report with:
            - Numerical score (0-100)
            - Clear verdict
            - Detailed evidence and reasoning
        """),
        agent=agent
    )


def create_quick_humanize_task(agent, input_text: str) -> Task:
    """
    Single-agent quick humanization task for fast processing
    """
    return Task(
        description=dedent(f"""
            Transform this AI-generated text into human-sounding content:
            
            ---TEXT---
            {input_text}
            ---END---
            
            Apply ALL of these transformations:
            
            1. VOCABULARY: Replace AI words (delve→explore, crucial→important, 
               leverage→use, utilize→use, comprehensive→complete, optimal→best)
            
            2. CONTRACTIONS: Add them (don't, won't, it's, that's, I'm, you're)
            
            3. SENTENCE VARIETY: Mix short punchy sentences. With longer, more 
               elaborate ones that explore the idea fully.
            
            4. PERSONALITY: Add opinions, rhetorical questions, casual touches
            
            5. IMPERFECTIONS: "I think", "probably", "actually", mild informality
            
            6. FLOW: Em-dashes—like this—parentheses (when useful), 
               start sentences with "And" or "But" occasionally
            
            IMPORTANT: Output ONLY the humanized text itself. 
            Do NOT include any analysis, notes, explanations, or meta-commentary.
            Just the clean, humanized text ready to use.
        """),
        expected_output="ONLY the humanized text with no additional commentary or analysis.",
        agent=agent
    )
