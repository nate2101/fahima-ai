# F.A.H.I.M.A AI Chat Bot
# A simple AI-powered chat bot in Python

import sys
from typing import List, Dict
import os

class FAHIMAI:
    """F.A.H.I.M.A AI - Flexible AI Multi-Interface Assistant"""
    
    def __init__(self, name: str = "F.A.H.I.M.A", use_llm: bool = False, model: str = "gpt-3.5-turbo"):
        self.name = name
        self.use_llm = use_llm
        self.model = model
        self.conversation_history: List[Dict[str, str]] = []
        
        # Try to initialize LLM if requested
        if use_llm:
            self._init_llm()
    
    def _init_llm(self):
        """Initialize the LLM API client."""
        api_key = os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY_ENV")
        if api_key:
            try:
                import openai
                openai.api_key = api_key
                self.openai = openai
                self.llm_available = True
            except ImportError:
                print("Warning: openai package not installed. Install with: pip install openai")
                self.llm_available = False
        else:
            print("Warning: No OPENAI_API_KEY found. LLM features disabled.")
            self.llm_available = False
    
    def chat(self, user_input: str) -> str:
        """Process user input and generate a response."""
        # Add user input to conversation history
        self.conversation_history.append({"role": "user", "content": user_input})
        
        # Try LLM if available, otherwise use keyword-based responses
        if getattr(self, 'llm_available', False) and self.use_llm:
            response = self._generate_llm_response(user_input)
        else:
            response = self._generate_response(user_input)
        
        # Add assistant response to history
        self.conversation_history.append({"role": "assistant", "content": response})
        
        return response
    
    def _generate_response(self, user_input: str) -> str:
        """Generate a response to user input using keyword-based logic."""
        user_input_lower = user_input.lower().strip()
        
        # Simple keyword-based responses
        if user_input_lower in ["hello", "hi", "hey"]:
            return f"Hello! I'm {self.name}, your AI assistant. How can I help you today?"
        
        if user_input_lower in ["how are you", "how are things"]:
            return "I'm doing well, thank you for asking! How about you?"
        
        if user_input_lower in ["bye", "goodbye", "exit"]:
            return "Goodbye! Have a great day!"
        
        # Default response for unrecognized input
        return f"I received your message: '{user_input}'. I'm still learning how to respond to that."
    
    def _generate_llm_response(self, user_input: str) -> str:
        """Generate a response using OpenAI API."""
        try:
            messages = self.conversation_history[-10:]  # Keep last 10 exchanges for context
            
            response = self.openai.ChatCompletion.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
            )
            
            assistant_response = response.choices[0].message.content
            if assistant_response:
                return assistant_response
            else:
                return "I received your message, but got an empty response from the AI."
                
        except Exception as e:
            # Fall back to keyword-based response if LLM fails
            print(f"LLM error: {e}")
            return self._generate_response(user_input)
    
    def get_history(self) -> List[Dict[str, str]]:
        """Get the conversation history."""
        return self.conversation_history
    
    def clear_history(self):
        """Clear the conversation history."""
        self.conversion_history = []

def main():
    """Main entry point for the chat bot."""
    print(f"=== {FAHIMAI().name} ===")
    print("Type 'bye' to exit.")
    print("Type 'llm' to enable LLM mode (requires OPENAI_API_KEY)")
    print("Type 'help' for available commands")
    
    bot = FAHIMAI()
    
    while True:
        try:
            user_input = input("> ").strip()
            
            if user_input.lower() in ["bye", "goodbye", "exit", "quit"]:
                print(bot.chat(user_input))
                break
            
            if user_input.lower() == "llm":
                # Try to enable LLM mode
                api_key = input("Enter your OpenAI API key: ").strip()
                if api_key:
                    os.environ["OPENAI_API_KEY"] = api_key
                    bot = FAHIMAI(use_llm=True)
                    print("LLM mode enabled! The chat bot will now use OpenAI GPT models.")
                else:
                    print("No API key provided. LLM mode disabled.")
                continue
            
            if user_input.lower() == "help":
                print("""
Available commands:
- hello/hi/hey: Greet the bot
- how are you: Ask about bot's status
- bye/goodbye/exit: Exit the chat
- llm: Enable LLM mode with OpenAI API
- help: Show this help message
- clear: Clear conversation history
- Any other message: Chat with the bot
                """)
                continue
            
            if user_input.lower() == "clear":
                bot.clear_history()
                print("Conversation history cleared.")
                continue
            
            response = bot.chat(user_input)
            print(f"{bot.name}: {response}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()