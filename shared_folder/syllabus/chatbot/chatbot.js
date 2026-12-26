document.addEventListener("DOMContentLoaded", function () {
    const chatButton = document.getElementById("iasi-chatbot-button");
    const chatWindow = document.getElementById("iasi-chatbot-window");
    const closeButton = document.getElementById("iasi-close-button");
    const chatInput = document.getElementById("iasi-chat-input");
    const sendButton = document.getElementById("iasi-send-button");
    const messagesArea = document.getElementById("iasi-chat-messages");

    if (!chatButton || !chatWindow || !closeButton ||
        !chatInput || !sendButton || !messagesArea) {
        console.error("IASI Chatbot: HTML elements not found.");
        return;
    }

    function addMessage(text, sender) {
        const row = document.createElement("div");
        row.className = "iasi-message " +
            (sender === "user" ? "iasi-user-message" : "iasi-bot-message");
        const bubble = document.createElement("div");
        bubble.className = "iasi-message-content";
        bubble.textContent = text;
        row.appendChild(bubble);
        messagesArea.appendChild(row);
        messagesArea.scrollTop = messagesArea.scrollHeight;
        return bubble;
    }

    async function sendMessage() {
    const message = chatInput.value.trim();
    if (!message || sendButton.disabled) return;

    addMessage(message, "user");
    chatInput.value = "";
    sendButton.disabled = true;
    const reply = addMessage("typing...", "bot");

    try {
        const response = await fetch(window.IASI_CHAT_URL, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: message })
        });
        const data = await response.json();
        reply.textContent = data.reply;
    } catch (error) {
        reply.textContent = "Server se connect nahi ho paya.";
    }

    sendButton.disabled = false;
    messagesArea.scrollTop = messagesArea.scrollHeight;
}
    chatButton.addEventListener("click", function () {
        chatWindow.style.display = "flex";
        chatInput.focus();
    });
    closeButton.addEventListener("click", function () {
        chatWindow.style.display = "none";
    });
    sendButton.addEventListener("click", sendMessage);
    chatInput.addEventListener("keydown", function (event) {
        if (event.key === "Enter") sendMessage();
    });

});