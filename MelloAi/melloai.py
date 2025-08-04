import re
import random
import pygame
from langchain_ollama import OllamaLLM
from langchain.prompts import PromptTemplate
from transformers import pipeline

# Using LLaMA 2 model
llm = OllamaLLM(model='llama2')

# Memory for past emotions
conversation_memory = []

# Load Hugging Face emotion detection model
emotion_classifier = pipeline("text-classification", model="bhadresh-savani/bert-base-go-emotion", top_k=1)

# Initialize pygame mixer for music
pygame.mixer.init()

def detect_emotion(text):
    text_lower = text.lower()

    # Define exceptions for all caps that should not be classified as angry or happy
    neutral_caps_exceptions = {"YES", "OK", "HELLO", "THANK YOU", "GOOD", "SURE", "ALRIGHT", "OKAY", "YUP", "YEAH"}
    happy_caps_exceptions = {"YAY", "AWESOME", "AMAZING", "GREAT", "FANTASTIC"}

    # Define exceptions for exclamation marks
    angry_exclamation_exceptions = {"hate this!", "terrible!", "mad!", "angry!", "furious!", "annoyed!", "pissed!", "mad!", "enraged!", "irritated!"}

    # Check for all caps exceptions
    if text.isupper():
        if text in neutral_caps_exceptions:
            return "neutral"
        elif text in happy_caps_exceptions:
            return "happy"
        elif len(text.split()) > 1:  # Multiple uppercase words
            return "angry"

    # Refined logic for specific cases
    if any(phrase in text_lower for phrase in ["feeling happy", "i am happy", "i'm happy", "so happy", "very happy", "extremely happy"]):
        return "happy"
    if any(phrase in text_lower for phrase in ["i am angry", "i'm angry", "so angry", "very angry", "extremely angry", "furious", "i hate this", "this is terrible"]):
        return "angry"

    # Hardcoded emotion detection based on keywords and emojis
    if text.isupper() or any(word in text_lower for word in ["angry", "furious", "annoyed", "hate", "pissed", "mad", "enraged", "irritated", "rage"]) or re.search(r"[😡😠😤]", text):
        return "angry"
    elif any(word in text_lower for word in ["bored", "nothing to do", "ugh", "boring"]) or re.search(r"[🥱😑]", text):
        return "bored"
    elif any(word in text_lower for word in ["oh great", "yeah right", "sure", "just what I needed", "wow amazing", "totally", "yea right", "of course", "how original", "how could I possibly", "I was just dying to"]) or re.search(r"[🙄😏]", text):
        return "sarcasm"
    elif any(word in text_lower for word in ["sad", "unhappy", "feeling down", "down", "kinda low", "not okay", "not feeling great", "bad", "shit", "trash"]) or re.search(r"[😭😢😞😔😟😕]", text):
        return "sad"
    elif any(word in text_lower for word in ["worthless", "nothing matters", "no point", "i give up", "what is the point of life", "i don't feel like living", "depressed", "hopeless", "i'm done", "i can't take it anymore", "i don't want to be here", "i'm tired of everything", "i feel empty"]):
        return "depression"
    elif any(word in text_lower for word in ["stressed", "under pressure", "too much work", "can't handle this", "so much stress", "stressed out", "overwhelmed", "anxiety", "panic", "nervous", "worried", "pressure", "exams", "submissions", "deadlines", "assignments", "projects"]) or re.search(r"[😰😨😱😓]", text):
        return "stress"
    elif "!" in text or re.search(r"[😃😁😂🤣😆😅😄🎉🎊💖✨]", text) or any(laugh in text_lower for laugh in ["haha", "hahaha", "lol", "lmao", "rofl", "feeling great", "feeling amazing", "feeling good", "am happy", "wow", "i feel better", "im doing good", "i'm doing good"]):
        return "happy"

    # Hugging Face model detection (backup for more accuracy)
    result = emotion_classifier(text)
    detected_emotion = result[0][0]['label']

    emotion_map = {
        "anger": "angry", "annoyance": "angry",
        "sadness": "sad", "grief": "sad",
        "despair": "depression", "remorse": "depression",
        "joy": "happy", "love": "happy", "excitement": "happy"
    }
    
    return emotion_map.get(detected_emotion, "neutral")

# Prompt Template
template = """
Previous emotions: {memory}
User emotion: {emotion}
DO NOT RESPOND HUMANLIKE with astrix and actions, expressions, or descriptions.
DO NOT Say hi, hello, after every message.
You are a chatbot meant for understanding and responding to human emotions.
Respond in a natural, friendly, and conversational way. Limit your response to 2-3 sentences.
Do not include any actions, expressions, or descriptions.
If asked a question, answer friendly and conversationally.
Use emojis wherever necessary to express your emotions.
Do not type facial expressions or actions.
User: {question}
"""

prompt = PromptTemplate.from_template(template)

# Exit commands
exit_commands = {"exit", "bye", "goodbye", "see you", "see you later", "later", "i'm out", "cya", "farewell"}
stop_music_commands = {"stop music", "pause song", "stop playing", "mute", "turn off music", "stop the music", "stop the song", "pause music", "stop the track", "stop the sound", "stop", "pause"}

# Animal guessing game function
def animal_guess_game(user_name):
    print(f"How about a quick game? Want to play an animal guessing game? (yes/no)")
    response = input().lower()
    if response == "yes":
        print("🎮 Think of an animal, and I'll try to guess it! Answer 'yes' or 'no' to my questions.")

# Akinator-like questions
        questions = {
            "Is it commonly kept as a pet?": {
                "yes": {
                    "Does it fly?": {
                        "yes": "parrot",
                        "no": {
                            "Does it swim?": {
                                "yes": "fish",
                                "no": {
                                    "Does it have fur?": {
                                        "yes": {
                                            "Does it have whiskers?": "cat",
                                            "no": "dog",
                                        }
                                    }
                                }
                            }
                        }
                    }
                },
                "no": {
                    "Is it a mammal?": {
                        "yes": {
                            "Is it large in size?": {
                                "yes": {
                                    "Does it have a mane?": {
                                        "yes": "lion",
                                        "no": {
                                            "Does it have a trunk?": {
                                                "yes": "elephant",
                                                "no": {
                                                    "Does it jump high?": {
                                                        "yes": "kangaroo",
                                                        "no": {
                                                            "Is it striped?": {
                                                                "yes": "tiger",
                                                                "no": "horse"
                                                            }
                                                        }
                                                    }
                                                }
                                            }
                                        }
                                    }
                                },
                                "no": {
                                    "Is it a predator?": {
                                        "yes": "wolf",
                                        "no": {
                                            "Is it commonly farmed?": {
                                                "yes": "cow",
                                                "no": "rabbit",
                                            }
                                        }
                                    }
                                }
                            }
                        },
                        "no": {
                            "Is it an aquatic animal?": {
                                "yes": {
                                    "Is it larger than common fish?": {
                                        "yes": {
                                            "Does it have sharp teeth?": {
                                                "yes": "shark",
                                                "no": "dolphin"
                                            }
                                        },
                                        "no": "some kinda fish"
                                    }
                                },
                                "no": {
                                    "Does it fly?": {
                                        "yes": "eagle",
                                        "no": {
                                            "Is it a reptile?": {
                                                "yes": {
                                                    "Does it have legs?": {
                                                        "yes": "lizard",
                                                        "no": "snake"
                                                    }
                                                },
                                                "no": "unknown animal"
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }

        def ask_question(questions):
            if isinstance(questions, str):
                print(f"Is it a {questions}? 🎉")
                response = input("Is that correct? (yes/no): ").strip().lower()
                if response == "yes":
                    print("Yay! I guessed it right! 😊")
                    return True
                else:
                    print("Oops! I couldn't guess your animal this time. 🐾")
                    return False
            
            question = list(questions.keys())[0]
            answers = questions[question]
            print(question)
            response = input("(yes/no): ").strip().lower()
            while response not in ["yes", "no"]:
                print("Please answer with 'yes' or 'no'")
                response = input("(yes/no): ").strip().lower()
            
            if response in answers:
                next_question = answers[response]
                return ask_question(next_question)
            else:
                print("Hmm, I don't know that one! You stumped me! 🐾")
                return False
        # Start the game
        ask_question(questions)
    else:
        print("Alright, let me know if you change your mind! 😊")

if __name__ == "__main__":
    # Ask for user's name at the beginning
    user_input = input("Hello I'm Mello! What's your name? 😊\n")
    user_name = re.sub(r"^(i'm|im|i am|my name is|hey i am|hey im|hey i'm|its|hi im|)\s+", "", user_input, flags=re.IGNORECASE).strip()
    print(f"Nice to meet you, {user_name}! How we feeling today? 😊")

    while True:
        question = input()

        # Detect emotion
        emotion = detect_emotion(question)
        print(f"[Detected Emotion: {emotion.upper()}]")

        # Update memory (keep last 5 interactions)
        conversation_memory.append(emotion)
        if len(conversation_memory) > 5:
            conversation_memory.pop(0)

        # Handle specific emotions
        if emotion == "depression":
            print(f"{user_name}, I'm really sorry you're feeling this way. 😔 Please talk to someone you trust or a professional. You're not alone. 💙")
            continue

        if emotion == "bored":
            animal_guess_game(user_name)
            continue

        if emotion == "sad":
            print(f"🎶 Oh no, {user_name}, you're feeling sad! Would you like me to play a song to cheer you up? (yes/no)")
            response = input().lower()
            if response == "yes":
                pygame.mixer.music.load(r"C:\\Users\\V. Rishi Varma\\Desktop\\MelloAi\\thebeetles.mp3")
                pygame.mixer.music.play()
                print("Playing a cheerful song for you! 🎵")
            else:
                print(f"I'm here for you, {user_name}. Let's talk about it. What's making you feel this way?")
                user_response = input()
                response = llm.invoke(template.format(memory=", ".join(conversation_memory), emotion="sad", question=user_response))
                print(response)
            continue

        if emotion == "angry":
            print(f"😡 You're angry, {user_name}. Want to hear a joke to lighten the mood? (yes/no)")
            response = input().lower()
            if response == "yes":
                response = llm.invoke(template.format(memory=", ".join(conversation_memory), emotion="angry", question="Tell me a very funny joke and nothing else before the joke. Do not start with anything like 'Sure thing,' 'Of course,' 'Let me explain,' etc. Just the joke."))
                print(response)
            else:
                print("I get it, sometimes we just need to vent. I'm here to listen. 😊")
            continue

        if emotion == "sarcasm":
            print(f"😒 Ooh, were being sarcastic now?")
            # AI-generated sarcastic response
            response = llm.invoke(input=template.format(memory=", ".join(conversation_memory), emotion="sarcasm", question="Give me an overly sarcastic response. Provide the sarcastic comment directly without any preamble or extra phrases like 'Here's a quick one.'"))
            print(response)
            continue

        if emotion == "stress":
            print(f"😰 I understand you're feeling stressed, {user_name}. Would you like some stress management tips? (yes/no)")
            tips_response = input().lower()
            if tips_response == "yes":
                response = llm.invoke(template.format(memory=", ".join(conversation_memory), emotion="stress", question="Give me 3 practical stress management tips for someone dealing with academic pressure. Make it concise and actionable."))
                print(response)
                print("\nWould you like to try a quick breathing exercise? (yes/no)")
                breathing_response = input().lower()
                if breathing_response == "yes":
                    print("Let's do a 4-7-8 breathing exercise:")
                    print("1. Breathe in through your nose for 4 seconds")
                    print("2. Hold your breath for 7 seconds")
                    print("3. Exhale slowly through your mouth for 8 seconds")
                    print("Repeat this 3 times. Take your time and focus on your breath. 🧘‍♀️")
            else:
                print(f"I'm here for you, {user_name}. If you want to talk more about what's stressing you out, I'm here to listen and support you.")
            continue

        # Stop music if requested
        if question.lower() in stop_music_commands:
            pygame.mixer.music.stop()
            print("Music stopped. 🎵")
            continue

        # Exit chatbot
        if question.lower() in exit_commands:
            print(f"Bye Byee {user_name}! 👋😃")
            break

        # AI-generated conversational response
        response = llm.invoke(template.format(memory=", ".join(conversation_memory), emotion=emotion, question=question))
        print(response)
