import os
import logging
import re
from dotenv import load_dotenv
from google import genai
from typing import List, Tuple

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()

# Initialize Gemini Client
api_key = os.getenv("GOOGLE_API_KEY")
client = None
if api_key:
    client = genai.Client(api_key=api_key)
else:
    logger.warning("GOOGLE_API_KEY not found. Agent will only use fallback logic.")

def get_extractive_fallback(text: str, mode: str) -> Tuple[str, List[str]]:
    """
    A simple deterministic extractive summarizer as a fallback.
    Splits text into sentences and selects top N based on mode.
    """
    # Simple sentence splitting
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    sentences = [s for s in sentences if len(s.split()) > 3] # Filter very short fragments
    
    if not sentences:
        return "Input text too short to summarize.", []

    # Map mode to number of sentences
    mode_map = {
        "short": (2, 3),
        "medium": (4, 5),
        "detailed": (6, 8)
    }
    
    count, kp_count = mode_map.get(mode.lower(), (2, 3))
    
    summary_sentences = sentences[:count]
    key_points = [s.strip() for s in sentences[:kp_count]]
    
    summary = " ".join(summary_sentences)
    return summary, key_points

def run_summarizer_agent(input_text: str, mode: str = "short") -> Tuple[str, List[str]]:
    """
    Main agent logic: Tries Gemini, falls back to extractive summarization on failure.
    """
    logger.info(f"Summarizing with mode: {mode}")
    
    prompt = f'''
    You are an AI summarization agent.
    Summarize the following text in {mode} format.
    
    Rules:
    - short = 2-3 lines
    - medium = 4-5 lines
    - detailed = 6-8 lines
    
    Return the result in this format:
    SUMMARY: [The summary text]
    KEY POINTS:
    - [Point 1]
    - [Point 2]
    ...
    
    Text:
    {input_text}
    '''

    if client:
        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt
            )
            
            if response and hasattr(response, 'text'):
                raw_text = response.text.strip()
                
                # Simple parsing of the structured response
                summary_part = ""
                key_points = []
                
                if "SUMMARY:" in raw_text:
                    parts = raw_text.split("KEY POINTS:")
                    summary_part = parts[0].replace("SUMMARY:", "").strip()
                    if len(parts) > 1:
                        kp_lines = parts[1].strip().split("\n")
                        key_points = [line.strip("- ").strip() for line in kp_lines if line.strip()]
                else:
                    summary_part = raw_text
                
                return summary_part, key_points

        except Exception as e:
            logger.error(f"Gemini API Error: {str(e)}. Using fallback.")
    
    # Fallback logic
    return get_extractive_fallback(input_text, mode)
