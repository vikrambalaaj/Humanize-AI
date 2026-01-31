"""
Humanize AI - Multi-Agent System
Crew Orchestration for Text Humanization

This module orchestrates the multi-agent pipeline that transforms
AI-generated text into authentic human-sounding content.

Supports: OpenRouter, OpenAI, and other OpenAI-compatible APIs
"""

from crewai import Crew, Process, LLM
from agents import get_all_agents
from tasks import (
    create_analysis_task,
    create_vocabulary_task,
    create_style_task,
    create_rhythm_task,
    create_imperfection_task,
    create_detection_review_task,
    create_quality_task,
    create_quick_humanize_task,
    create_ai_detection_task
)
import os
from dotenv import load_dotenv

load_dotenv()

# OpenRouter configuration
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

# Ollama configuration (local)
OLLAMA_BASE_URL = "http://localhost:11434/v1"

# Models on OpenRouter - with openrouter/ prefix for litellm
# Note: Free models vary - these are low-cost options
OPENROUTER_FREE_MODELS = {
    "llama-3.2-3b": "openrouter/meta-llama/llama-3.2-3b-instruct",
    "llama-3.1-8b": "openrouter/meta-llama/llama-3.1-8b-instruct",
    "gemma-2-9b": "openrouter/google/gemma-2-9b-it",
    "mistral-7b": "openrouter/mistralai/mistral-7b-instruct",
    "qwen-2.5-7b": "openrouter/qwen/qwen-2.5-7b-instruct",
    "deepseek-chat": "openrouter/deepseek/deepseek-chat",
    "nous-hermes": "openrouter/nousresearch/hermes-3-llama-3.1-405b",
    "openchat": "openrouter/openchat/openchat-7b",
}

# Local Ollama models (runs on your machine)
OLLAMA_MODELS = {
    "llama3.2": "llama3.2",
    "llama3.1": "llama3.1",
    "mistral": "mistral",
    "mixtral": "mixtral",
    "phi3": "phi3",
    "gemma2": "gemma2",
    "qwen2.5": "qwen2.5",
    "deepseek-coder": "deepseek-coder",
}

# Combined models dict (for backward compatibility)
OPENROUTER_MODELS = {**OPENROUTER_FREE_MODELS}


class HumanizeCrew:
    """
    Orchestrates the multi-agent text humanization pipeline.
    
    Modes:
    - Full: 7 agents working sequentially for maximum humanization
    - Quick: Single agent for fast processing
    - Balanced: 3 key agents for good balance of speed and quality
    
    Supports: OpenRouter Free Models, Ollama (local), and OpenAI-compatible APIs
    """
    
    def __init__(
        self, 
        model_name: str = None, 
        temperature: float = 0.7,
        use_openrouter: bool = True,
        use_ollama: bool = False,
        api_key: str = None
    ):
        """
        Initialize the crew with specified LLM settings.
        
        Args:
            model_name: Model to use (e.g., "llama-3.1-8b", "mistral-7b")
            temperature: Creativity setting (0.0-1.0)
            use_openrouter: Use OpenRouter API with free models (default True)
            use_ollama: Use local Ollama instance (default False)
            api_key: API key (uses env var if not provided)
        """
        self.use_openrouter = use_openrouter
        self.use_ollama = use_ollama
        self.temperature = temperature
        
        # Get API key (not needed for Ollama)
        if api_key:
            self.api_key = api_key
        elif use_openrouter:
            self.api_key = os.getenv("OPENROUTER_API_KEY")
        else:
            self.api_key = os.getenv("OPENAI_API_KEY", "not-needed")
        
        # Set model name with smart defaults
        if use_ollama:
            default_model = "llama3.2"
            self.model_name = model_name or os.getenv("MODEL_NAME", default_model)
            # Map short names to Ollama format
            if self.model_name in OLLAMA_MODELS:
                self.model_name = OLLAMA_MODELS[self.model_name]
        else:
            default_model = "llama-3.1-8b"  # Free model!
            self.model_name = model_name or os.getenv("MODEL_NAME", default_model)
            # Map short model names to OpenRouter format
            if self.model_name in OPENROUTER_FREE_MODELS:
                self.model_name = OPENROUTER_FREE_MODELS[self.model_name]
        
        # Create LLM based on provider using CrewAI native LLM class
        if use_ollama:
            # Local Ollama
            self.llm = LLM(
                model=f"ollama/{self.model_name}",
                base_url=OLLAMA_BASE_URL,
                temperature=self.temperature,
            )
        elif use_openrouter:
            # OpenRouter (free models) - model already has openrouter/ prefix
            self.llm = LLM(
                model=self.model_name,
                api_key=self.api_key,
                temperature=self.temperature,
            )
        else:
            # Direct OpenAI
            self.llm = LLM(
                model=self.model_name,
                api_key=self.api_key,
                temperature=self.temperature,
            )
        
        self.agents = get_all_agents(self.llm)
    
    def run_full_pipeline(self, input_text: str, verbose: bool = True) -> dict:
        """
        Run the full 7-agent pipeline for maximum humanization.
        Best for: Important content, longer texts, when quality matters most.
        """
        # Create tasks in sequence
        analysis_task = create_analysis_task(
            self.agents["pattern_analyst"], 
            input_text
        )
        
        vocabulary_task = create_vocabulary_task(
            self.agents["vocabulary_specialist"],
            [analysis_task]
        )
        
        style_task = create_style_task(
            self.agents["style_transformer"],
            [analysis_task, vocabulary_task]
        )
        
        rhythm_task = create_rhythm_task(
            self.agents["rhythm_specialist"],
            [style_task]
        )
        
        imperfection_task = create_imperfection_task(
            self.agents["imperfection_specialist"],
            [rhythm_task]
        )
        
        detection_task = create_detection_review_task(
            self.agents["detection_reviewer"],
            [imperfection_task]
        )
        
        quality_task = create_quality_task(
            self.agents["quality_guardian"],
            input_text,
            [detection_task]
        )
        
        # Create and run the crew
        crew = Crew(
            agents=[
                self.agents["pattern_analyst"],
                self.agents["vocabulary_specialist"],
                self.agents["style_transformer"],
                self.agents["rhythm_specialist"],
                self.agents["imperfection_specialist"],
                self.agents["detection_reviewer"],
                self.agents["quality_guardian"],
            ],
            tasks=[
                analysis_task,
                vocabulary_task,
                style_task,
                rhythm_task,
                imperfection_task,
                detection_task,
                quality_task
            ],
            process=Process.sequential,
            verbose=verbose
        )
        
        result = crew.kickoff()
        
        return {
            "mode": "full",
            "agents_used": 7,
            "result": str(result),
            "raw_output": result
        }
    
    def run_balanced_pipeline(self, input_text: str, verbose: bool = True) -> dict:
        """
        Run a balanced 3-agent pipeline for good quality with reasonable speed.
        Best for: Most use cases, medium-length content.
        """
        # Analysis task
        analysis_task = create_analysis_task(
            self.agents["pattern_analyst"],
            input_text
        )
        
        # Combined style and vocabulary transformation
        style_task = create_style_task(
            self.agents["style_transformer"],
            [analysis_task]
        )
        
        # Final detection review
        detection_task = create_detection_review_task(
            self.agents["detection_reviewer"],
            [style_task]
        )
        
        crew = Crew(
            agents=[
                self.agents["pattern_analyst"],
                self.agents["style_transformer"],
                self.agents["detection_reviewer"],
            ],
            tasks=[
                analysis_task,
                style_task,
                detection_task
            ],
            process=Process.sequential,
            verbose=verbose
        )
        
        result = crew.kickoff()
        
        return {
            "mode": "balanced",
            "agents_used": 3,
            "result": str(result),
            "raw_output": result
        }
    
    def run_quick_pipeline(self, input_text: str, verbose: bool = True) -> dict:
        """
        Run a quick single-agent humanization for fast processing.
        Best for: Short content, quick edits, when speed matters most.
        """
        quick_task = create_quick_humanize_task(
            self.agents["style_transformer"],
            input_text
        )
        
        crew = Crew(
            agents=[self.agents["style_transformer"]],
            tasks=[quick_task],
            process=Process.sequential,
            verbose=verbose
        )
        
        result = crew.kickoff()
        
        return {
            "mode": "quick",
            "agents_used": 1,
            "result": str(result),
            "raw_output": result
        }
    
    def detect_ai(self, input_text: str, verbose: bool = True) -> dict:
        """
        Detect if text is AI-generated using the AI Detection Agent.
        
        Returns:
            dict with AI detection results and analysis
        """
        detection_task = create_ai_detection_task(
            self.agents["ai_detector"],
            input_text
        )
        
        crew = Crew(
            agents=[self.agents["ai_detector"]],
            tasks=[detection_task],
            process=Process.sequential,
            verbose=verbose
        )
        
        result = crew.kickoff()
        
        return {
            "mode": "detection",
            "result": str(result),
            "raw_output": result
        }
    
    def humanize(
        self, 
        input_text: str, 
        mode: str = "balanced",
        verbose: bool = True
    ) -> dict:
        """
        Main entry point for humanization.
        
        Args:
            input_text: The AI-generated text to humanize
            mode: "full", "balanced", or "quick"
            verbose: Whether to show agent progress
            
        Returns:
            dict with result and metadata
        """
        if mode == "full":
            return self.run_full_pipeline(input_text, verbose)
        elif mode == "quick":
            return self.run_quick_pipeline(input_text, verbose)
        else:
            return self.run_balanced_pipeline(input_text, verbose)


def humanize_text(
    text: str,
    mode: str = "balanced",
    model: str = None,
    temperature: float = 0.7,
    verbose: bool = False,
    use_openrouter: bool = True,
    use_ollama: bool = False,
    api_key: str = None
) -> str:
    """
    Convenience function to humanize text.
    
    Args:
        text: AI-generated text to humanize
        mode: "full" (7 agents), "balanced" (3 agents), or "quick" (1 agent)
        model: Model name (e.g., "llama-3.1-8b", "mistral-7b")
        temperature: LLM temperature (default: 0.7)
        verbose: Show agent progress
        use_openrouter: Use OpenRouter free models (default True)
        use_ollama: Use local Ollama (default False)
        api_key: API key (uses env var if not provided)
        
    Returns:
        Humanized text string
    """
    crew = HumanizeCrew(
        model_name=model, 
        temperature=temperature,
        use_openrouter=use_openrouter,
        use_ollama=use_ollama,
        api_key=api_key
    )
    result = crew.humanize(text, mode=mode, verbose=verbose)
    return result["result"]


def get_available_models() -> dict:
    """Return available FREE models for OpenRouter."""
    return OPENROUTER_FREE_MODELS


def get_ollama_models() -> dict:
    """Return available Ollama models."""
    return OLLAMA_MODELS


def get_all_model_options() -> dict:
    """Return all available models (free OpenRouter + Ollama)."""
    return {
        "openrouter_free": OPENROUTER_FREE_MODELS,
        "ollama": OLLAMA_MODELS
    }


def detect_ai_text(
    text: str,
    model: str = None,
    temperature: float = 0.3,  # Lower temp for more consistent detection
    verbose: bool = False,
    use_openrouter: bool = True,
    use_ollama: bool = False,
    api_key: str = None
) -> str:
    """
    Detect if text is AI-generated using the AI Detection Agent.
    
    Args:
        text: Text to analyze
        model: Model name
        temperature: LLM temperature (lower = more consistent)
        verbose: Show agent progress
        use_openrouter: Use OpenRouter
        use_ollama: Use local Ollama
        api_key: API key
        
    Returns:
        Detection analysis string
    """
    crew = HumanizeCrew(
        model_name=model, 
        temperature=temperature,
        use_openrouter=use_openrouter,
        use_ollama=use_ollama,
        api_key=api_key
    )
    result = crew.detect_ai(text, verbose=verbose)
    return result["result"]


def smart_humanize(
    text: str,
    target_score: float = 40.0,  # Target AI score below this
    max_iterations: int = 5,
    model: str = None,
    temperature: float = 0.7,
    verbose: bool = True,
    use_openrouter: bool = True,
    use_ollama: bool = False,
    api_key: str = None,
    callback: callable = None  # Callback for progress updates
) -> dict:
    """
    Smart humanization loop - keeps humanizing until AI detection passes.
    
    Args:
        text: AI-generated text to humanize
        target_score: Stop when AI detection score is below this (0-100)
        max_iterations: Maximum humanization attempts
        model: Model name
        temperature: LLM temperature
        verbose: Show progress
        use_openrouter: Use OpenRouter
        use_ollama: Use local Ollama
        api_key: API key
        callback: Optional callback function for progress updates
        
    Returns:
        dict with final text, iterations, and detection history
    """
    from detector import detect_ai
    
    current_text = text
    history = []
    
    for iteration in range(max_iterations):
        # Step 1: Detect AI
        if verbose:
            print(f"\n{'='*60}")
            print(f"🔍 ITERATION {iteration + 1}: Checking AI Detection...")
            print(f"{'='*60}")
        
        detection = detect_ai(current_text)
        score = detection["final_score"]
        verdict = detection["verdict"]
        
        history.append({
            "iteration": iteration + 1,
            "score": score,
            "verdict": verdict,
            "text_preview": current_text[:100] + "..."
        })
        
        if callback:
            callback({
                "stage": "detection",
                "iteration": iteration + 1,
                "score": score,
                "verdict": verdict
            })
        
        if verbose:
            print(f"📊 Score: {score:.1f}/100 - {verdict}")
        
        # Step 2: Check if we've passed
        if score < target_score:
            if verbose:
                print(f"\n✅ SUCCESS! Score {score:.1f} is below target {target_score}")
                print(f"   Text now appears HUMAN-WRITTEN!")
            
            return {
                "success": True,
                "final_text": current_text,
                "final_score": score,
                "final_verdict": verdict,
                "iterations": iteration + 1,
                "history": history,
                "message": f"Successfully humanized in {iteration + 1} iteration(s)!"
            }
        
        # Step 3: Humanize the text
        if verbose:
            print(f"\n🔄 Score {score:.1f} > {target_score}, humanizing...")
        
        if callback:
            callback({
                "stage": "humanizing",
                "iteration": iteration + 1,
                "score": score
            })
        
        # Use quick mode for faster iteration
        crew = HumanizeCrew(
            model_name=model,
            temperature=temperature,
            use_openrouter=use_openrouter,
            use_ollama=use_ollama,
            api_key=api_key
        )
        
        # Use quick mode for reliable, fast humanization
        result = crew.humanize(current_text, mode="quick", verbose=verbose)
        current_text = result["result"]
        
        if verbose:
            print(f"\n✨ Humanized text (iteration {iteration + 1}):")
            print(f"   {current_text[:200]}...")
    
    # Max iterations reached
    final_detection = detect_ai(current_text)
    
    return {
        "success": final_detection["final_score"] < target_score,
        "final_text": current_text,
        "final_score": final_detection["final_score"],
        "final_verdict": final_detection["verdict"],
        "iterations": max_iterations,
        "history": history,
        "message": f"Completed {max_iterations} iterations. Final score: {final_detection['final_score']:.1f}/100"
    }


if __name__ == "__main__":
    # Example usage
    sample_text = """
    Artificial intelligence is revolutionizing the landscape of modern technology. 
    It is crucial to understand that AI leverages sophisticated algorithms to 
    facilitate comprehensive data analysis. Furthermore, these robust systems 
    utilize machine learning paradigms to deliver optimal results. In conclusion, 
    the implementation of AI solutions is essential for organizations seeking to 
    enhance their operational efficiency and maintain competitive advantage in 
    today's rapidly evolving digital ecosystem.
    """
    
    print("=" * 60)
    print("HUMANIZE AI - Multi-Agent Text Transformation")
    print("=" * 60)
    print("\nOriginal Text:")
    print(sample_text)
    print("\n" + "=" * 60)
    print("Processing with balanced pipeline...")
    print("=" * 60 + "\n")
    
    result = humanize_text(sample_text, mode="balanced", verbose=True)
    
    print("\n" + "=" * 60)
    print("HUMANIZED RESULT:")
    print("=" * 60)
    print(result)
