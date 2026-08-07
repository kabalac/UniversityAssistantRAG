const sendButton = document.getElementById("send-btn");
const questionInput = document.getElementById("question");
const chatBox = document.getElementById("chat-box");

let isSending = false;

// ------------------------
// Event Listeners
// ------------------------

sendButton.addEventListener("click", sendMessage);

questionInput.addEventListener("keydown", function (event) {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault();
        sendMessage();

    }

});

// ------------------------
// Helpers
// ------------------------

function getTime() {

    return new Date().toLocaleTimeString([], {
        hour: "2-digit",
        minute: "2-digit"
    });

}

function scrollToBottom() {

    chatBox.scrollTop = chatBox.scrollHeight;

}

// ------------------------
// Main
// ------------------------

async function sendMessage() {

    if (isSending) return;

    const question = questionInput.value.trim();

    if (!question) return;

    isSending = true;

    sendButton.disabled = true;
    sendButton.innerText = "Sending...";

    // ------------------------
    // User Message
    // ------------------------

    chatBox.innerHTML += `
    <div class="message user">
        <div class="bubble">
            <strong>👤 You</strong>
            <br><br>
            ${question}
            <div class="time">${getTime()}</div>
        </div>
    </div>
    `;

    questionInput.value = "";

    scrollToBottom();

    // ------------------------
    // Thinking Message
    // ------------------------

    chatBox.innerHTML += `
    <div class="message bot" id="thinking-message">
        <div class="bubble">

            <strong>🎓 University Assistant</strong>

            <br><br>

            <div class="typing">
                Thinking
                <span>.</span>
                <span>.</span>
                <span>.</span>
            </div>

        </div>
    </div>
    `;

    scrollToBottom();

    try {

        const response = await fetch("/ask", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })

        });

        const data = await response.json();

        const thinking = document.getElementById("thinking-message");

        if (thinking) {

            thinking.remove();

        }

        // ------------------------
        // Sources
        // ------------------------

        let sourceHTML = "";

        if (data.sources && data.sources.length > 0) {

            sourceHTML = `
            <div class="sources-container">

                <div class="sources-title">

                    📄 Sources

                </div>
            `;

            data.sources.forEach(source => {

                sourceHTML += `
                <a
                    class="source-card"
                    href="${source.url}"
                    target="_blank"
                    rel="noopener noreferrer">

                    📄 ${source.document}

                    <small>p.${source.page}</small>

                </a>
                `;

            });

            sourceHTML += `</div>`;

        }

        // ------------------------
        // AI Response
        // ------------------------

        chatBox.innerHTML += `
        <div class="message bot">

            <div class="bubble">

                <strong>🎓 University Assistant</strong>

                <br><br>

                ${marked.parse(data.answer)}

                ${sourceHTML}

                <div class="time">

                    ${getTime()}

                </div>

            </div>

        </div>
        `;

    }
    catch (error) {

        const thinking = document.getElementById("thinking-message");

        if (thinking) {

            thinking.remove();

        }

        chatBox.innerHTML += `
        <div class="message bot">

            <div class="bubble">

                <strong>❌ Error</strong>

                <br><br>

                Unable to connect to the server.

                <div class="time">

                    ${getTime()}

                </div>

            </div>

        </div>
        `;

    }
    finally {

        sendButton.disabled = false;
        sendButton.innerText = "Send";

        isSending = false;

        questionInput.focus();

        scrollToBottom();

    }

}