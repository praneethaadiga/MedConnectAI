async function sendMessage() {
  let input = document.getElementById("message");

  let message = input.value;

  if (message === "") return;

  let chat = document.getElementById("chat-box");

  chat.innerHTML += `
        <div class="text-end mb-3">
            <b>You</b><br>
            ${message}
        </div>
    `;

  input.value = "";

  const response = await fetch("/chatbot/ask", {
    method: "POST",

    headers: {
      "Content-Type": "application/json",
    },

    body: JSON.stringify({
      message: message,
    }),
  });

  const data = await response.json();

  chat.innerHTML += `
        <div class="text-start mb-3">
            <b>AI</b><br>
            ${data.answer}
        </div>
    `;

  chat.scrollTop = chat.scrollHeight;
}
