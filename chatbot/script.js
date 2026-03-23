// // 


// async function sendMessage() {

//     let input = document.getElementById("message");
//     let chatbox = document.getElementById("chatbox");

//     let message = input.value.trim();

//     if (message === "") return;

//     // ⏱️ Start timer
//     let startTime = Date.now();

//     // Show user message
//     chatbox.innerHTML += `
//         <div class="message user">
//             ${message}
//             <div class="time">${new Date().toLocaleTimeString()}</div>
//         </div>
//     `;

//     input.value = "";

//     let typingId = "typing-" + Date.now();

//     // Show processing
//     chatbox.innerHTML += `
//         <div class="message bot typing" id="${typingId}">
//             Processing
//         </div>
//     `;

//     chatbox.scrollTop = chatbox.scrollHeight;

//     try {
//         const response = await fetch("http://localhost:5000/chat", {
//             method: "POST",
//             headers: {
//                 "Content-Type": "application/json"
//             },
//             body: JSON.stringify({ message: message })
//         });

//         const data = await response.json();

//         // ⏱️ End timer
//         let endTime = Date.now();
//         let timeTaken = ((endTime - startTime) / 1000).toFixed(2);

//         // Delay for smooth UI
//         await new Promise(res => setTimeout(res, 800));

//         // Replace typing
//         document.getElementById(typingId).innerHTML = `
//             ${data.reply}
//             <div class="time">⏱️ ${timeTaken}s</div>
//         `;

//     } catch (error) {
//         document.getElementById(typingId).innerHTML = "❌ Error";
//     }

//     chatbox.scrollTop = chatbox.scrollHeight;
// }


// // 🔽 Dropdown autofill
// function fillSample() {
//     let selected = document.getElementById("issueSelect").value;
//     document.getElementById("message").value = selected;
// }


// // ⌨️ Enter key
// document.getElementById("message").addEventListener("keypress", function (e) {
//     if (e.key === "Enter") {
//         sendMessage();
//     }
// });

const STORAGE_KEY = "vehicle_chat_history";

// 🔹 Load chat history on page load
window.onload = function () {
    loadChatHistory();
};

async function sendMessage() {

    let input = document.getElementById("message");
    let chatbox = document.getElementById("chatbox");

    let message = input.value.trim();
    if (message === "") return;

    let startTime = Date.now();

    // Save user message
    addMessage("user", message);

    input.value = "";

    let typingId = "typing-" + Date.now();

    // Show typing
    chatbox.innerHTML += `
        <div class="message bot typing" id="${typingId}">
            Processing
        </div>
    `;

    chatbox.scrollTop = chatbox.scrollHeight;

    try {
        const response = await fetch("http://localhost:5000/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();

        let endTime = Date.now();
        let timeTaken = ((endTime - startTime) / 1000).toFixed(2);

        await new Promise(res => setTimeout(res, 800));

        let reply = data.reply;

        // Replace typing
        document.getElementById(typingId).remove();

        addMessage("bot", reply, timeTaken);

    } catch (error) {
        document.getElementById(typingId).innerHTML = "❌ Error";
    }

    chatbox.scrollTop = chatbox.scrollHeight;
}


// 🔹 Add message to UI + storage
function addMessage(sender, text, timeTaken = null) {

    let chatbox = document.getElementById("chatbox");

    let time = new Date().toLocaleTimeString();

    let html = `
        <div class="message ${sender}">
            ${text}
            <div class="time">
                ${time} ${timeTaken ? ` | ⏱️ ${timeTaken}s` : ""}
            </div>
        </div>
    `;

    chatbox.innerHTML += html;

    // Save to localStorage
    let history = JSON.parse(localStorage.getItem(STORAGE_KEY)) || [];

    history.push({
        sender: sender,
        text: text,
        time: time,
        duration: timeTaken
    });

    localStorage.setItem(STORAGE_KEY, JSON.stringify(history));
}


// 🔹 Load chat history
function loadChatHistory() {
    let chatbox = document.getElementById("chatbox");

    let history = JSON.parse(localStorage.getItem(STORAGE_KEY)) || [];

    history.forEach(msg => {
        chatbox.innerHTML += `
            <div class="message ${msg.sender}">
                ${msg.text}
                <div class="time">
                    ${msg.time} ${msg.duration ? ` | ⏱️ ${msg.duration}s` : ""}
                </div>
            </div>
        `;
    });

    chatbox.scrollTop = chatbox.scrollHeight;
}


// 🔹 Clear chat history
function clearChat() {
    localStorage.removeItem(STORAGE_KEY);
    document.getElementById("chatbox").innerHTML = "";
}


// 🔽 Dropdown autofill
function fillSample() {
    let selected = document.getElementById("issueSelect").value;
    document.getElementById("message").value = selected;
}


// ⌨️ Enter key
document.getElementById("message").addEventListener("keypress", function (e) {
    if (e.key === "Enter") {
        sendMessage();
    }
});