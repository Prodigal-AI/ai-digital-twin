import re

class VoiceResponseFormatter:
    """
    Formats text responses for voice output (short sentences, no URLs, no tables).
    """
    @staticmethod
    def format_for_voice(text: str) -> str:
        # Remove URLs
        text = re.sub(r'http\S+', '', text)
        
        # Remove Markdown tables (basic)
        text = re.sub(r'\|.*\|', '', text)
        
        # Limit sentence length (basic approximation)
        sentences = text.split('.')
        short_sentences = [s.strip() for s in sentences if len(s.strip()) > 0][:3]
        
        formatted_text = ". ".join(short_sentences)
        if formatted_text and not formatted_text.endswith('.'):
            formatted_text += '.'
            
        return formatted_text or "I'm sorry, I couldn't format the response for voice."
