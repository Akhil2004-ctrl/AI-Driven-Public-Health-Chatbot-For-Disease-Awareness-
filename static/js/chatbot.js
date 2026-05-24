let timer = null;

// Speak Telugu + English
function speak(text) {
  let msg = new SpeechSynthesisUtterance(text);
  msg.lang = "te-IN";   // Telugu voice
  msg.rate = 0.9;
  speechSynthesis.speak(msg);
}

// Add message to chat
function add(text, cls, speakOut=false) {
  let d = document.createElement("div");
  d.className = cls;
  d.innerText = text;
  chatBox.appendChild(d);
  chatBox.scrollTop = chatBox.scrollHeight;

  if (speakOut && cls === "bot") {
    speak(text);
  }
}

// Auto-send after typing stops
function autoSend() {
  clearTimeout(timer);

  timer = setTimeout(() => {
    let t = symptoms.value.trim();
    if (!t) return;

    add(t, "user");
    symptoms.value = "";

    fetch("/analyze", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ symptoms: t })
    })
    .then(r => r.json())
    .then(d => {

      let reply =
        "Risk: " + d.risk_en + " / " + d.risk_te + "\n\n" +
        "Guidance:\n" +
        d.guidance_en + "\n" +
        d.guidance_te + "\n\n" +
        "Doctor Question:\n" +
        d.follow_up;

      add(reply, "bot", true); // 🔊 voice enabled
    });

  }, 800);
}

// Telugu Voice Input
function voice() {
  let r = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
  r.lang = "te-IN";
  r.start();
  r.onresult = e => {
    symptoms.value = e.results[0][0].transcript;
    autoSend();
  };
}

function pdf() {
  window.location = "/download";
}
function checkAppointment(text) {
  if (text.toLowerCase().includes("book")) {
    fetch("/book-appointment", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({})
    })
    .then(r => r.json())
    .then(d => {
      let msg =
        d.message_en + "\n" +
        d.message_te + "\n\n" +
        "Doctor: " + d.details.doctor + "\n" +
        "Date: " + d.details.date + " " + d.details.time;

      add(msg, "bot", true);
    });
    return true;
  }
  return false;
}
