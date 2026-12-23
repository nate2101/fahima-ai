# F.A.H.I.M.A AI Chat Bot
# A simple AI-powered chat bot in Python

import sys
from typing import List, Dict

class FAHIMAI:
    """F.A.H.I.M.A AI - Flexible AI Multi-Interface Assistant"""
    
    def __init__(self, name: str = "F.A.H.I.M.A"):
        self.name = name
        self.conversation_history: List[Dict[str, str]] = []
    
    def chat(self, user_input: str) -> str:
        """Process user input and generate a response."""
        # Add user input to conversation history
        self.conversation_history.append({"role": "user", "content": user_input})
        
        # Simple response logic - in a real implementation,
        # this would call an LLM API
        response = self._generate_response(user_input)
        
        # Add assistant response to history
        self.conversation_history.append({"role": "assistant", "content": response})
        
        return response
    
    def _generate_response(self, user_input: str) -> str:
        """Generate a response to user input."""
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
    
    def get_history(self) -> List[Dict[str, str]]:
        """Get the conversation history."""
        return self.conversation_history

def main():
    """Main entry point for the chat bot."""
    print(f"=== {FAHIMAI().name} ===")
    print("Type 'bye' to exit.")
    
    bot = FAHIMAI()
    
    while True:
        try:
            user_input = input("> ").strip()
            
            if user_input.lower() in ["bye", "goodbye", "exit", "quit"]:
                print(bot.chat(user_input))
                break
            
            response = bot.chat(user_input)
            print(f"{bot.name}: {response}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()