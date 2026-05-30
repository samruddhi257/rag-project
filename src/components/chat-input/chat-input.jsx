import { useRef, useEffect } from "react";
import "./chat-input.css"

function ChatInput({ question, handleChange, handleSend, loading, handleKey }) {
    const inputRef = useRef(null)
    useEffect(() => {
        inputRef.current.focus()
    }, [loading])

    return (
        <div className="input-container">
            <input className="chat-input"
                ref={inputRef}
                type="text"
                placeholder="Ask your question"
                value={question}
                onChange={handleChange}
                onKeyDown={handleKey}
                disabled={loading}
            />

            <button className="send-button"
                onClick={handleSend}
                disabled={loading}
            >
                Send
            </button>
        </div>
    )
}

export default ChatInput;