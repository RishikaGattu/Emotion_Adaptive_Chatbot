# HCI Elements in MelloAi Project

## 1. Website UI (Buttons, Layout, and Interaction)

### a. Chatbot Modal
- **Modal Window:** Chatbot appears as a modal overlay, focusing user attention and separating the chat from the rest of the site.
- **Header:** Includes a logo and a close (“×”) button for easy exit.
- **Chat Window:** Shows the conversation history, with clear distinction between user and bot messages.
- **Input Area:**
  - **Text Field:** For typing messages.
  - **Send Button:** For submitting messages.
  - **Enter Key Support:** Users can press Enter to send a message, improving accessibility and speed.
- **Emotion Display:** After the first user message, the detected emotion and an emoji are shown, providing immediate feedback and emotional awareness.
- **Auto-Scroll:** The chat window automatically scrolls to the latest message, ensuring the user always sees the most recent interaction.
- **Yes/No Buttons for All Multi-Turn Flows:** For all yes/no follow-up questions (including stress, anger, sadness, boredom, and every step of the animal guessing game), the UI displays clear, accessible Yes/No buttons directly above the input area. This ensures users can respond quickly and intuitively, reducing friction and error.
- **Bot Typing Animation:** When the bot is generating a response, a “Mello is typing…” indicator is shown for realism and feedback.
- **Sound Feedback:** A sound plays when a new bot message arrives, providing an auditory cue for new activity and reinforcing the feedback loop.
- **Draggable Modal:** The chatbot modal can be dragged around the screen for user comfort and flexibility.

## 2. The Chatbot Itself (Conversational HCI)

### a. Multi-Turn, Contextual Conversation
- **Session Management:** Each user gets a unique session, so the chatbot remembers the conversation context (e.g., name, pending actions).
- **Emotion Detection:** The bot analyzes each message for emotion and adapts its responses accordingly (e.g., offers tips for stress, jokes for anger, games for boredom).
- **Follow-Up Questions:** For certain emotions and games, the bot asks follow-up yes/no questions and adapts its flow based on the user’s answer. The robust Yes/No button system ensures these are always accessible.
- **Pending Actions:** The backend tracks what the bot is “waiting for” (e.g., a yes/no answer), enabling multi-step, interactive conversations.
- **Animal Guessing Game:** The animal guessing game now uses Yes/No buttons for every question, and robustly handles all user answers, providing a seamless and interactive experience.

### b. Emotional and Multimodal Feedback
- **EmotionBox Component:** Shows the detected emotion and an emoji, helping users feel “seen” and understood.
- **Emotionally Intelligent Responses:** The bot’s replies are tailored to the detected emotion, offering support, encouragement, or fun as appropriate.
- **Sound Feedback:** Every new bot message is accompanied by a sound, providing immediate auditory feedback and making the interaction more engaging.
- **Visual Feedback:** The Yes/No buttons, bot typing animation, and emotion display all provide clear, immediate visual feedback for every user action.

### c. Accessibility and Usability
- **Clear Visual Distinction:** User and bot messages are styled differently for easy reading.
- **Responsive Input:** The chat input is always available and responsive, with visual feedback (disabled state) when waiting for a reply.
- **Error Handling:** If something goes wrong, the bot apologizes and prompts the user to try again.
- **Accessible Button Flows:** Yes/No buttons are always available for all relevant questions, making the experience accessible to all users, including those who may have difficulty typing.

---
