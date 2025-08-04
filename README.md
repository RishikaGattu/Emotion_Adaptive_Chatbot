# MelloAi - Emotion Adaptive Chatbot

MelloAi is an intelligent, emotion-adaptive chatbot designed to respond according to the user's emotional state. By combining powerful NLP models like LLaMA 2 with Hugging Face's emotion detection capabilities, MelloAi aims to simulate emotionally intelligent conversations. Additionally, it uses Pygame to launch simple games when boredom or disengagement is detected.

## Key Features

- **Emotion Detection**  
  Uses pre-trained models from Hugging Face to analyze and classify the user's input into emotions such as happy, sad, angry, or bored.

- **Emotion-Aware Responses**  
  Based on the detected emotion, the chatbot generates relevant and empathetic responses using LLaMA 2.

- **Game Integration**  
  When boredom is detected, MelloAi uses Pygame to launch interactive mini-games that engage the user and uplift their mood.

- **Contextual Conversation**  
  Maintains a flow of conversation with contextual awareness, enabling a more natural and personalized interaction.

## Technologies Used

- Python  
- LLaMA 2 (Meta AI)  
- Hugging Face Transformers  
- Pygame  

## How It Works

1. The user inputs a message to the chatbot.
2. The message is processed through a Hugging Face emotion detection model.
3. The detected emotion guides LLaMA 2 to generate an appropriate response.
4. If boredom or disinterest is detected, a mini-game is launched using Pygame.
5. The chatbot maintains a short-term memory of previous user emotions to improve response quality.

