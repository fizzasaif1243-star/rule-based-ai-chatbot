def main():
    # 1. Knowledge Base: Dictionary with 5+ intents (O(1) lookup)
    responses = {
        "hello": "Greetings! How can I assist you with your system logic today?",
        "hi": "Hello! Ready to build some deterministic guardrails?",
        "help": "I can help you understand the architecture. Try asking about 'white box' or 'guardrails'.",
        "white box": "A white box system ensures 100% hard-coded safety with zero hallucination risk.",
        "guardrails": "Guardrails act as a deterministic filter for probabilistic LLM outputs.",
        "status": "System is stable. Logic engine running at optimal efficiency.",
    }

    print("--- DecodeLabs Rule-Based Logic Engine Initialized ---")
    print("Type 'exit' to terminate the continuous digital loop.\n")

    # 2. Input Loop: Continuous 'while' cycle
    while True:
        # User input collection
        raw_input = input("You: ")
        
        # 3. Sanitization & Normalization: Lowercase and strip whitespace
        clean_input = raw_input.lower().strip()
        
        # 4. Exit Strategy: Clean break command
        if clean_input == "exit":
            print("Terminating loop. Guardrails deactivated. Goodbye!")
            break
            
        # 5. Fallback Strategy: Atomic operation using .get()
        reply = responses.get(clean_input, "I do not understand. Input does not match any predefined rule.")
        
        print(f"Bot: {reply}\n")

if __name__ == "__main__":
    main()