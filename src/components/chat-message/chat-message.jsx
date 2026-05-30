import "./chat-message.css";

function ChatMessage({ role, content }) {
    return (
        <div className={`message ${role}`}>
            {/* {answer} */}
            {/* <h4> {role} </h4> */}
            <p>{content} </p>
        </div>
    )
}

export default ChatMessage;