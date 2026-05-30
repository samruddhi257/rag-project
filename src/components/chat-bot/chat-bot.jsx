import React, { useState, useRef, useEffect } from "react";
import ChatMessage from "../chat-message/chat-message";
import ChatInput from "../chat-input/chat-input";
import "./chat-bot.css";

function ChatBot() {
    const [question, setQuestion] = useState("");
    // const [answer, setAnswer] = useState("")
    const [messages, setMessages] = useState([])
    const [loading, setLoading] = useState(false)
    const messageEndRef = useRef(null)

    useEffect(() => {
        scroll()
    }, [messages])

    function scroll() {
        messageEndRef.current?.scrollIntoView({
            behavior: "smooth"
        })
    }

    function handleChange(e) {
        setQuestion(e.target.value)
    }

    function handleKey(e) {
        if (e.key === "Enter") {
            handleSend()
        }
    }

    async function handleSend() {

        const userMessage = {
            role: "user",
            content: question
        }
        setMessages((previousMessages) => [
            ...previousMessages,
            userMessage
        ])
        setQuestion("")
        setLoading(true)

        try {
            const response = await fetch("http://127.0.0.1:8000/chat",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        question: question
                    })
                }
            )
            const data = await response.json()
            const aiMessage = {
                role: "assistant",
                content: data.answer
            }
            setMessages((previousMessages) => [
                ...previousMessages,
                aiMessage
            ])
        }
        catch (error) {
            console.log(error)
            const errorMessage = {
                role: "assistant",
                content: "Sorry, something went wrong."
            }

            setMessages((previousMessages) => [
                ...previousMessages,
                errorMessage
            ])
        }
        finally {
            setLoading(false)
            // setQuestion("")
        }
    }


    return (
        <div className="chat-container">
            <div className="chat-heading">
                Workplace AI
            </div>
            {/* <ChatMessage answer={answer} /> */}
            <div className="messages-container">

                {
                    messages.length === 0 && (
                        <div className="empty-screen">
                            <h2>
                                Welcome to Workplace AI Assistant!
                            </h2>
                            <p>
                                Get quick answers about workplace processes,
                                IT support, HR policies, remote access,
                                leave requests, and more.
                            </p>
                        </div>
                    )
                }

                {messages.map((message, index) => (
                    <ChatMessage
                        key={index}
                        role={message.role}
                        content={message.content}
                    />
                ))}

                {/* {loading && (<p>Thinking...</p>)} */}
                {loading && (
                    <ChatMessage
                        role="assistant"
                        content="Thinking..."
                    />
                )}

                <div ref={messageEndRef}></div>
            </div>
            <ChatInput
                question={question}
                handleChange={handleChange}
                handleSend={handleSend}
                handleKey={handleKey}
                loading={loading}
            />
        </div>
    )
}

export default ChatBot;