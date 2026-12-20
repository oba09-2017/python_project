const form = document.querySelector("#chat-form");
const promptInput = document.querySelector("#prompt");
const sendButton = document.querySelector("#send-button");
const messages = document.querySelector("#messages");
const welcome = document.querySelector("#welcome");
const sidebar = document.querySelector("#sidebar");
const scrim = document.querySelector("#scrim");

const replies = [
  "That’s a great question. I can help you break it into smaller steps and find a clear way forward.",
  "Here’s a simple approach: start with the goal, gather the key details, then turn the idea into one small action you can take today.",
  "I’d be happy to help with that. Share a little more context and I can make the answer more specific to what you need."
];

function addMessage(text, role) {
  const message = document.createElement("div");
  message.className = `message ${role}`;
  message.innerHTML = role === "assistant"
    ? `<span class="message-avatar assistant-mark">✦</span><div class="message-content">${text}</div>`
    : `<div class="message-content"></div>`;
  if (role === "user") message.querySelector(".message-content").textContent = text;
  messages.appendChild(message);
  message.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

function showTyping() {
  const typing = document.createElement("div");
  typing.className = "message assistant";
  typing.id = "typing";
  typing.innerHTML = '<span class="message-avatar assistant-mark">✦</span><div class="typing"><i></i><i></i><i></i></div>';
  messages.appendChild(typing);
}

function sendMessage(text) {
  const cleanText = text.trim();
  if (!cleanText) return;
  welcome.hidden = true;
  addMessage(cleanText, "user");
  promptInput.value = "";
  promptInput.style.height = "auto";
  sendButton.disabled = true;
  showTyping();
  setTimeout(() => {
    document.querySelector("#typing")?.remove();
    addMessage(replies[Math.floor(Math.random() * replies.length)], "assistant");
  }, 850);
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  sendMessage(promptInput.value);
});

promptInput.addEventListener("input", () => {
  promptInput.style.height = "auto";
  promptInput.style.height = `${Math.min(promptInput.scrollHeight, 130)}px`;
  sendButton.disabled = !promptInput.value.trim();
});

promptInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});

document.querySelectorAll(".suggestion").forEach((button) => {
  button.addEventListener("click", () => sendMessage(button.dataset.prompt));
});

document.querySelector("#new-chat").addEventListener("click", () => {
  messages.replaceChildren();
  welcome.hidden = false;
  promptInput.focus();
  closeSidebar();
});

function closeSidebar() {
  sidebar.classList.remove("open");
  scrim.classList.remove("visible");
}

document.querySelector("#open-sidebar").addEventListener("click", () => {
  sidebar.classList.add("open");
  scrim.classList.add("visible");
});
document.querySelector("#close-sidebar").addEventListener("click", closeSidebar);
scrim.addEventListener("click", closeSidebar);
