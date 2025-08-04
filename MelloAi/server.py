from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import re
import melloai
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files for music
app.mount("/static", StaticFiles(directory="static"), name="static")

class ChatRequest(BaseModel):
    message: str
    session_id: str

class ChatResponse(BaseModel):
    bot_messages: List[str]
    detected_emotion: Optional[str]
    emotion_emoji: Optional[str]
    show_yesno: Optional[bool] = False

# Emoji map for emotion display
EMOJI_MAP = {
    "angry": "😡",
    "sarcasm": "😒",
    "distress": "😰",
    "sad": "😢",
    "depression": "💙",
    "fear": "😨",
    "bored": "🥱",
    "stress": "😓",
    "happy": "😃",
    "neutral": "🙂",
}

# Store session state
sessions = {}

# --- Song file configuration ---
# Place your MP3 file in a 'static' folder in your project root (same level as server.py)
# Example: static/cheerful_song.mp3
SONG_URL = "http://localhost:8000/static/cheerful_song.mp3"  # Update this if you change the filename or host

def extract_name(user_input):
    return re.sub(r"^(i'm|im|i am|my name is|hey i am|hey im|hey i'm|its)\s+", "", user_input, flags=re.IGNORECASE).strip()

# Animal guessing game logic (stateless, but can be made stateful if needed)
def animal_guess_game(state, user_message=None):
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
                                        "Does it have whiskers?": {
                                            "yes": "cat",
                                            "no": "dog"
                                        }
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

    # Initialize game state if not present
    if 'game' not in state or not state['game']:
        state['game'] = {
            'current_node': questions,
            'history': [],
            'last_question': None,
        }
        first_question = list(questions.keys())[0]
        state['game']['last_question'] = first_question
        return ["🎮 Let's play an animal guessing game! Think of an animal, and I'll try to guess it! You can answer 'yes' or 'no' to my questions.", first_question], None, None

    game = state['game']
    node = game['current_node']
    history = game['history']
    last_question = game.get('last_question')

    # If user_message is provided, traverse the tree using last_question
    if user_message and last_question:
        answer = user_message.lower()
        history.append((last_question, answer))
        # Traverse the tree according to history
        temp_node = questions
        for q, ans in history:
            if isinstance(temp_node, dict) and q in temp_node:
                # If answer is not found, but only one possible answer exists, follow that path
                if ans in temp_node[q]:
                    temp_node = temp_node[q][ans]
                else:
                    possible_answers = list(temp_node[q].keys())
                    if len(possible_answers) == 1:
                        temp_node = temp_node[q][possible_answers[0]]
                    else:
                        temp_node = None
                        break
            else:
                temp_node = None
                break
        node = temp_node
        game['current_node'] = node

    # If node is a string, it's a guess
    if isinstance(node, str):
        state['game'] = None
        state['pending_action'] = None
        return [f"It's a {node}! 🎉"], node, None
    elif isinstance(node, dict):
        next_question = list(node.keys())[0]
        game['last_question'] = next_question
        return [next_question], None, None
    else:
        state['game'] = None
        state['pending_action'] = None
        return ["I couldn't guess your animal this time. Can you try again with a different one? 😊"], None, None

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(req: ChatRequest):
    if req.session_id not in sessions:
        sessions[req.session_id] = {
            'user_name': None,
            'initialized': False,
            'game': None,
            'pending_action': None,
            'last_animal_guess': None,
        }
    state = sessions[req.session_id]
    bot_messages = []
    emotion = None
    emotion_emoji = None
    user_message = req.message.strip()

    # Handle pending actions (multi-turn flows) FIRST
    if state.get('pending_action') == 'angry_joke':
        if user_message.lower() == 'yes':
            response = melloai.llm.invoke(input=melloai.template.format(memory="", emotion="angry", question="Tell me a very funny joke and nothing else before the joke. Do not start with anything like 'Sure thing,' 'Of course,' 'Let me explain,' etc. Just the joke."))
            bot_messages.append(response)
        else:
            bot_messages.append("Alright, let me know if you change your mind!")
        state['pending_action'] = None
        return ChatResponse(bot_messages=bot_messages, detected_emotion="angry", emotion_emoji=EMOJI_MAP["angry"], show_yesno=False)

    if state.get('pending_action') == 'sad_music':
        if user_message.lower() == 'yes':
            bot_messages.append("Playing a cheerful song for you! 🎵")
            bot_messages.append(SONG_URL)  # Send the song URL to the frontend
        else:
            bot_messages.append(f"I'm here for you, {state['user_name']}. Let's talk about it. What's making you feel this way?")
            response = melloai.llm.invoke(melloai.template.format(memory="", emotion="sad", question=user_message))
            bot_messages.append(response)
        state['pending_action'] = None
        return ChatResponse(bot_messages=bot_messages, detected_emotion="sad", emotion_emoji=EMOJI_MAP["sad"], show_yesno=False)

    if state.get('pending_action') == 'bored_game_confirm':
        if user_message.lower() == 'yes':
            msgs, _, pending = animal_guess_game(state)
            bot_messages.extend(msgs)
            state['pending_action'] = pending
            # Always show Yes/No for the first animal question
            return ChatResponse(bot_messages=bot_messages, detected_emotion="bored", emotion_emoji=EMOJI_MAP["bored"], show_yesno=True)
        else:
            bot_messages.append("Alright, let me know if you change your mind! 😊")
            state['game'] = None
            state['pending_action'] = None
        return ChatResponse(bot_messages=bot_messages, detected_emotion="bored", emotion_emoji=EMOJI_MAP["bored"], show_yesno=False)

    if state.get('pending_action') == 'animal_guess_confirm':
        if user_message.lower() == 'yes':
            bot_messages.append("Yay! I guessed it right! 😊")
            state['game'] = None
            state['pending_action'] = None
            state['last_animal_guess'] = None
        else:
            if state['game'] and state['game']['history']:
                state['game']['history'].pop()
            msgs, _, pending = animal_guess_game(state)
            bot_messages.append("Oops! Let me try again.")
            bot_messages.extend(msgs)
            state['pending_action'] = pending
        return ChatResponse(bot_messages=bot_messages, detected_emotion=None, emotion_emoji=None, show_yesno=False)

    if state.get('pending_action') == 'stress_tips_confirm':
        if user_message.lower() == 'yes':
            response = melloai.llm.invoke(melloai.template.format(memory="", emotion="stress", question="Give me 3 practical stress management tips for someone dealing with academic pressure. Make it concise and actionable."))
            bot_messages.append(response)
            bot_messages.append("Would you like to try a quick breathing exercise? (yes/no)")
            state['pending_action'] = 'stress_breathing_confirm'
            return ChatResponse(bot_messages=bot_messages, detected_emotion="stress", emotion_emoji=EMOJI_MAP["stress"], show_yesno=True)
        else:
            bot_messages.append(f"I'm here for you, {state['user_name']}. If you want to talk more about what's stressing you out, I'm here to listen and support you.")
            state['pending_action'] = None
            return ChatResponse(bot_messages=bot_messages, detected_emotion="stress", emotion_emoji=EMOJI_MAP["stress"], show_yesno=False)

    if state.get('pending_action') == 'stress_breathing_confirm':
        if user_message.lower() == 'yes':
            bot_messages.append("Let's do a 4-7-8 breathing exercise:")
            bot_messages.append("1. Breathe in through your nose for 4 seconds")
            bot_messages.append("2. Hold your breath for 7 seconds")
            bot_messages.append("3. Exhale slowly through your mouth for 8 seconds")
            bot_messages.append("Repeat this 3 times. Take your time and focus on your breath. 🧘‍♀️")
        else:
            bot_messages.append("No problem! Let me know if you need anything else.")
        state['pending_action'] = None
        return ChatResponse(bot_messages=bot_messages, detected_emotion="stress", emotion_emoji=EMOJI_MAP["stress"], show_yesno=False)

    # If not initialized, extract name
    if not state['initialized']:
        state['user_name'] = extract_name(user_message)
        bot_messages.append(f"Nice to meet you, {state['user_name']}! How we feeling today? 😊")
        state['initialized'] = True
        return ChatResponse(bot_messages=bot_messages, detected_emotion=None, emotion_emoji=None)

    # If in animal guessing game
    if state.get('game'):
        msgs, animal, pending = animal_guess_game(state, user_message)
        bot_messages.extend(msgs)
        if animal:
            bot_messages.append("Yay! I guessed it right! 😊")
            state['game'] = None
            return ChatResponse(bot_messages=bot_messages, detected_emotion=None, emotion_emoji=None, show_yesno=False)
        else:
            # Still in the game, so show Yes/No buttons for each question
            state['pending_action'] = None
            return ChatResponse(bot_messages=bot_messages, detected_emotion=None, emotion_emoji=None, show_yesno=True)

    # Detect emotion
    emotion = melloai.detect_emotion(user_message)
    emotion_emoji = EMOJI_MAP.get(emotion, "🙂")

    # Handle specific emotions and set pending actions
    if emotion == "depression":
        bot_messages.append(f"{state['user_name']}, I'm really sorry you're feeling this way. 😔 Please consider talking to someone who can help, like a trusted friend or a professional. You're not alone. 💙")
    elif emotion == "bored":
        bot_messages.append(f"😴 Oh no, {state['user_name']}, boredom strikes again! 🤦How about a game? Type 'yes' to play or 'no' to skip.")
        state['game'] = None
        state['pending_action'] = 'bored_game_confirm'
        return ChatResponse(bot_messages=bot_messages, detected_emotion=emotion, emotion_emoji=emotion_emoji, show_yesno=True)
    elif emotion == "sad":
        bot_messages.append(f"🎶 Oh no, {state['user_name']}, you're feeling sad! Would you like me to play a song to cheer you up? (yes/no)")
        state['pending_action'] = 'sad_music'
        return ChatResponse(bot_messages=bot_messages, detected_emotion=emotion, emotion_emoji=emotion_emoji, show_yesno=True)
    elif emotion == "angry":
        bot_messages.append(f"😡 Oh no, {state['user_name']}, you're angry! Would you like to hear a joke to lighten the mood? (yes/no)")
        state['pending_action'] = 'angry_joke'
        return ChatResponse(bot_messages=bot_messages, detected_emotion=emotion, emotion_emoji=emotion_emoji, show_yesno=True)
    elif emotion == "sarcasm":
        bot_messages.append(f"😒 Ooh, were being sarcastic now?")
        response = melloai.llm.invoke(input=melloai.template.format(memory="", emotion="sarcasm", question="Give me an overly sarcastic response. Provide the sarcastic comment directly without any preamble or extra phrases like 'Here's a quick one.'"))
        bot_messages.append(response)
    elif emotion == "fear":
        bot_messages.append(f"😨 You're feeling scared, {state['user_name']}? Let's take your mind off of it!")
        response = melloai.llm.invoke(input=melloai.template.format(memory="", emotion="fear", question="Give me a distraction to help with fear. Provide the response directly without any preamble or extra phrases like 'of course.'"))
        bot_messages.append(response)
    elif emotion == "distress":
        bot_messages.append(f"�� You're stressed, {state['user_name']}? Here's a helpful tip for stress relief!")
        response = melloai.llm.invoke(input=melloai.template.format(memory="", emotion="stress", question="Give me a practical, actionable stress-relief tip. Focus on quick, effective techniques that can be done anywhere. Provide the tip directly without any preamble or extra phrases like 'here's a tip' or 'try this'."))
        bot_messages.append(response)
    elif emotion == "happy":
        response = melloai.llm.invoke(input=melloai.template.format(memory="", emotion=emotion, question=user_message))
        bot_messages.append(response)
    elif emotion == "stress":
        bot_messages.append(f"😰 I understand you're feeling stressed, {state['user_name']}. Would you like some stress management tips? (yes/no)")
        state['pending_action'] = 'stress_tips_confirm'
        return ChatResponse(bot_messages=bot_messages, detected_emotion=emotion, emotion_emoji=emotion_emoji, show_yesno=True)
    else:
        response = melloai.llm.invoke(input=melloai.template.format(memory="", emotion=emotion, question=user_message))
        bot_messages.append(response)

    return ChatResponse(bot_messages=bot_messages, detected_emotion=emotion, emotion_emoji=emotion_emoji)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:app", host="127.0.0.1", port=8000, reload=True) 