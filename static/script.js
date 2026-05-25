async function sendMessage() {

    let input = document.getElementById("user-input");

    let message = input.value;

    if(message.trim() === ""){
        return;
    }

    let chatBox = document.getElementById("chat-box");

    // USER MESSAGE
    chatBox.innerHTML += `
    <div class="user-message">
        ${message}
    </div>
    `;

    // SEND TO FLASK
    let response = await fetch("/get", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: message
        })

    });

    let data = await response.json();

    // BOT MESSAGE
    chatBox.innerHTML += `
    <div class="bot-message">
        ${data.reply}
    </div>
    `;

    input.value = "";

    chatBox.scrollTop = chatBox.scrollHeight;
}

function sendOption(option){

    document.getElementById("user-input").value = option;

    sendMessage();
}