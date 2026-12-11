
const chat = document.getElementById("chat");
const input = document.getElementById("message-input");
const sendButton = document.getElementById("send-button");
const welcome = document.getElementById("welcome");

let isProcessing = false;

function addMessage(sender, message) {
    if (welcome) {
        welcome.remove();
    }

    const messageElement = document.createElement("div");

    messageElement.classList.add("message", sender);
    messageElement.textContent = message;

    chat.appendChild(messageElement);
    chat.scrollTop = chat.scrollHeight;

    return messageElement;
}

async function sendMessage() {

    if (isProcessing) return;

    const message = input.value.trim();

    if (!message) return;

    isProcessing = true;

    addMessage("user", message);
    input.value = "";

    sendButton.disabled = true;

    const thinkingMessage = addMessage(
        "assistant",
        "Verity is thinking..."
    );

    try {
        const response = await window.pywebview.api.send_message(message);

        thinkingMessage.textContent = response;

    } catch (error) {
        thinkingMessage.textContent = "Unable to communicate with Verity.";
        console.error(error);
    }

    isProcessing = false;
    sendButton.disabled = false;
    input.focus();
}

sendButton.addEventListener("click", sendMessage);

input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        sendMessage();
    }
});
