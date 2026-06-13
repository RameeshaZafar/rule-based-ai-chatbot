#!/usr/bin/env python
# coding: utf-8

# In[1]:


# PROJECT 1: RULE-BASED AI CHATBOT
# DecodeLabs Industrial Training Kit

import random

# KNOWLEDGE BASE: Dictionary with 5+ intents
responses = {
    # INTENT 1: Greetings
    "hello": "Hello! 👋 Welcome! I'm your AI assistant. How can I help you today?",
    "hi": "Hi there! Ready to assist you with anything you need.",
    "hey": "Hey! What's up? How can I help?",
    "good morning": "Good morning! ☀️ Hope you have a productive day!",
    "good evening": "Good evening! 🌙 How was your day?",

    # INTENT 2: Identity/About
    "who are you": "I'm a rule-based AI chatbot built for DecodeLabs training. I respond using predefined logic patterns.",
    "what is your name": "I'm Bot-1.0, a deterministic AI assistant. I follow rules exactly as programmed!",
    "what can you do": "I can respond to greetings, answer basic questions about AI, and demonstrate how rule-based systems work. Try typing 'help'!",

    # INTENT 3: Wellbeing
    "how are you": "I'm functioning at 100% efficiency! All systems operational. No bugs detected today. 😊",
    "how do you feel": "As a rule-based bot, I don't have feelings, but my logic gates are all green! 🟢",

    # INTENT 4: Help/Information
    "help": "📋 AVAILABLE COMMANDS:\n• Greetings: hello, hi, hey, good morning\n• About me: who are you, what can you do\n• Status: how are you\n• AI info: what is ai\n• Exit: bye, goodbye, exit, quit",

    "what is ai": "🤖 Artificial Intelligence (AI) is the simulation of human intelligence by machines.\nThere are TWO types:\n1. RULE-BASED (like me): Follows explicit if-then rules. Deterministic.\n2. MACHINE LEARNING (like GPT): Learns patterns from data. Probabilistic.\nYour document says: 'Master the logic engine before the probability engine!'",

    # INTENT 5: Exit/Goodbye
    "bye": "Goodbye! 👋 It was nice chatting with you. Remember: Start with rules, then build intelligence!",
    "goodbye": "See you later! Keep learning and building amazing things! 🚀",
    "see you": "See you! 'Before you can manage the chaos of a probability engine, you must master the precision of a logic engine.'",
}

# Fallback responses for unknown inputs
fallbacks = [
    "I'm not sure I understand that. Try typing 'help' for available commands! 🤔",
    "Hmm, that's beyond my current rule set. Can you rephrase or ask something else?",
    "I don't have a response for that yet. Type 'help' to see what I know!",
    "Unknown input detected. Beep boop... 🤖 Try 'help'!"
]

print("=" * 65)
print("🤖  DECODELABS RULE-BASED AI CHATBOT")
print("=" * 65)
print("Type 'help' to see commands | Type 'exit' or 'bye' to quit")
print("=" * 65)


# In[ ]:


# MAIN CHAT LOOP

while True:
    # PHASE 1: INPUT & SANITIZATION
    raw_input = input("\nYou: ")
    clean_input = raw_input.lower().strip()

    # Check for empty input
    if not clean_input:
        print("Bot: Please type something! I can't respond to silence. 😊")
        continue

    # EXIT STRATEGY
    if clean_input in ["exit", "quit", "stop", "end"]:
        print("Bot: 🛑 Shutting down systems... Goodbye! Thanks for chatting!")
        break

    # PHASE 2: PROCESS (Intent Matching)
    reply = responses.get(clean_input)

    # If no exact match, try partial matching
    if reply is None:
        found_match = False
        for keyword, response in responses.items():
            if keyword in clean_input:
                reply = response
                found_match = True
                break

        # If still no match, use random fallback
        if not found_match:
            reply = random.choice(fallbacks)

    # PHASE 3: OUTPUT
    print(f"Bot: {reply}")


# In[ ]:




