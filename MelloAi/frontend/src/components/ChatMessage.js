import React from "react";

export default function ChatMessage({ message, isUser }) {
  return (
    <div
      style={{
        alignSelf: isUser ? "flex-end" : "flex-start",
        background: isUser ? "#e1d7fa" : "#fff",
        color: "#333",
        borderRadius: "12px",
        padding: "0.7rem 1.1rem",
        maxWidth: "80%",
        boxShadow: "0 1px 4px #e0d0f7",
        marginBottom: "0.2rem",
      }}
    >
      {message}
    </div>
  );
} 