import React, { useState, useRef, useEffect } from "react";
import ChatMessage from "./ChatMessage";
import EmotionBox from "./EmotionBox";
import useSound from 'use-sound';
import messageSound from '../assets/message.mp3';

// Assets and configuration
const logo = process.env.PUBLIC_URL + "/logo512.png";
const BACKEND_URL = "http://localhost:8000/chat";

/**
 * Generates or retrieves a unique session ID for the chat
 * This helps maintain conversation context between messages
 */
function getSessionId() {
  if (!window._melloai_session) {
    window._melloai_session = Math.random().toString(36).slice(2);
  }
  return window._melloai_session;
}

/**
 * ChatbotModal Component
 * Renders the main chat interface with:
 * - Message history
 * - Emotion detection display
 * - Input field for user messages
 * - Real-time communication with backend
 */
export default function ChatbotModal({ onClose }) {
  // State management
  const [messages, setMessages] = useState([
    { text: "Hello I'm Mello! What's your name? 😊", isUser: false },
  ]);
  const [input, setInput] = useState("");
  const [emotion, setEmotion] = useState("");
  const [emotionEmoji, setEmotionEmoji] = useState("");
  const [waiting, setWaiting] = useState(false);
  const [showYesNo, setShowYesNo] = useState(false);
  const [botTyping, setBotTyping] = useState(false);
  const chatRef = useRef();
  const [play] = useSound(messageSound);

  // Auto-scroll to bottom when new messages arrive
  useEffect(() => {
    if (chatRef.current) {
      chatRef.current.scrollTop = chatRef.current.scrollHeight;
    }
  }, [messages, emotion]);

  // Helper function to detect yes/no questions
  function isYesNoPrompt(msg) {
    const prompts = [
      'would you like',
      'do you want',
      'type \'yes\' to play or \'no\' to skip',
      'to play or not',
      'is that correct? (yes/no)',
      'answer \'yes\' or \'no\'',
      'yes/no',
    ];
    return prompts.some(p => msg.toLowerCase().includes(p));
  }

  /**
   * Sends a message to the backend and handles the response
   * Includes:
   * - Message validation
   * - Backend communication
   * - Response handling with typing effect
   * - Error handling
   */
  async function sendMessage(customInput) {
    const userMsg = customInput || input.trim();
    if (!userMsg || waiting) return;
    setMessages((msgs) => [...msgs, { text: userMsg, isUser: true }]);
    setInput("");
    setWaiting(true);
    setBotTyping(true);
    try {
      const res = await fetch(BACKEND_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message: userMsg,
          session_id: getSessionId(),
        }),
      });
      const data = await res.json();
      for (let i = 0; i < data.bot_messages.length; ++i) {
        await new Promise((r) => setTimeout(r, 600));
        setMessages((msgs) => [...msgs, { text: data.bot_messages[i], isUser: false }]);
        play();
      }
      setEmotion(data.detected_emotion);
      setEmotionEmoji(data.emotion_emoji);
      setShowYesNo(!!data.show_yesno);
    } catch (e) {
      setMessages((msgs) => [
        ...msgs,
        { text: "Sorry, something went wrong. Please try again.", isUser: false },
      ]);
    }
    setWaiting(false);
    setBotTyping(false);
  }

  // Handle Enter key press in input field
  function handleInputKey(e) {
    if (e.key === "Enter") sendMessage();
  }

  // Only show emotion after the first user message
  const showEmotion = emotion && messages.filter(m => m.isUser).length > 0;

  return (
    <div className="modal-bg">
      <div className="chatbot-modal draggable">
        {/* Chat header with logo and close button */}
        <div className="chatbot-header">
          <span>
            <img src={logo} alt="MelloAi" />
            MelloAi Chatbot
          </span>
          <button className="chatbot-close" onClick={onClose}>
            ×
          </button>
        </div>

        {/* Chat window with message history and emotion display */}
        <div className="chat-window" ref={chatRef}>
          {messages.map((msg, i) => {
            // If the message is a song URL, render an audio player
            if (
              typeof msg.text === "string" &&
              msg.text.startsWith("http://localhost:8000/static/") &&
              msg.text.endsWith(".mp3")
            ) {
              return (
                <audio key={i} controls autoPlay style={{ width: "100%", margin: "1rem 0" }}>
                  <source src={msg.text} type="audio/mpeg" />
                  Your browser does not support the audio element.
                </audio>
              );
            }
            // Otherwise, render as normal
            return <ChatMessage key={i} message={msg.text} isUser={msg.isUser} />;
          })}
          {showEmotion && <EmotionBox emotion={emotion} emotion_emoji={emotionEmoji} />}
          {botTyping && <div className="bot-typing">Mello is typing...</div>}
        </div>

        {/* Yes/No buttons above the input area */}
        {showYesNo && (
          <div className="yesno-btn-row" style={{ marginBottom: '0.5rem' }}>
            <button className="yesno-btn" onClick={() => { setShowYesNo(false); sendMessage('yes'); }}>Yes</button>
            <button className="yesno-btn" onClick={() => { setShowYesNo(false); sendMessage('no'); }}>No</button>
          </div>
        )}

        {/* Input area with text field and send button */}
        <div className="chat-input-row">
          <input
            className="chat-input"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleInputKey}
            placeholder="Type your message..."
            disabled={waiting}
          />
          <button className="send-btn" onClick={() => sendMessage()} disabled={waiting}>
            Send
          </button>
        </div>
      </div>
    </div>
  );
} 