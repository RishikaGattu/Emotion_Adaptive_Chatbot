import React, { useState } from "react";
import ChatbotModal from "./components/ChatbotModal";
import "./App.css";

// Logo path for the MelloAi branding
const logo = process.env.PUBLIC_URL + "/logo512.png";

/**
 * Main App component that renders the landing page and chat interface
 * Features:
 * - Landing page with feature cards
 * - Chat modal that can be toggled
 * - Responsive design for all screen sizes
 */
export default function App() {
  // State to control chat modal visibility
  const [showChat, setShowChat] = useState(false);

  return (
    <>
      {/* Header with logo and navigation */}
      <div className="header">
        <img src={logo} alt="MelloAi" />
        <span className="header-title">MelloAi</span>
        <div className="header-nav">
          <button onClick={() => setShowChat(true)}>Chat</button>
        </div>
      </div>

      {/* Landing page content */}
      <div className="landing">
        <img src={logo} alt="MelloAi" className="landing-logo" />
        <div className="landing-title">Chat with Emotion & Fun</div>
        <div className="landing-desc">
          Meet MelloAi, your emotionally intelligent chat companion who understands how you feel and keeps the conversation fun and engaging!
        </div>
        <button className="landing-btn" onClick={() => setShowChat(true)}>
          Start Chatting with MelloAi
        </button>

        {/* Feature cards highlighting key capabilities */}
        <div className="landing-features">
          <div className="feature-card">
            <span className="emoji">❤️</span>
            <h3>Emotional Intelligence</h3>
            <div>MelloAi understands your emotions and responds with empathy and care.</div>
          </div>
          <div className="feature-card">
            <span className="emoji">😃</span>
            <h3>Fun Conversations</h3>
            <div>Enjoy lighthearted chats filled with humor, wit, and personality.</div>
          </div>
          <div className="feature-card">
            <span className="emoji">🎉</span>
            <h3>Always Engaging</h3>
            <div>Experience dynamic conversations that keep you coming back for more.</div>
          </div>
        </div>
      </div>

      {/* Chat modal that appears when showChat is true */}
      {showChat && <ChatbotModal onClose={() => setShowChat(false)} />}
    </>
  );
}
