import React from "react";

export default function EmotionBox({ emotion, emotion_emoji }) {
  if (!emotion || !emotion_emoji) return null;
  return (
    <div className="emotion-box">
      <span className="emotion-emoji">{emotion_emoji}</span>
      <span className="emotion-label">{emotion}</span>
    </div>
  );
} 