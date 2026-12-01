
const question = document.getElementById("question");
const answer = document.getElementById("answer");
const askBtn = document.getElementById("askBtn");
const micBtn = document.getElementById("micBtn");
const voiceStatus = document.getElementById("voiceStatus");

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, c => ({
    "&": "&amp;",
    "<": "&lt;",
    ">": "&gt;",
    '"': "&quot;",
    "'": "&#39;"
  }[c]));
}

function listHtml(items) {
  return `<ul>${(items || []).map(x => `<li>${escapeHtml(x)}</li>`).join("")}</ul>`;
}

function tableHtml(rows) {
  return `<div class="table-wrap"><table class="practical-table"><thead><tr><th>Component / reagent</th><th>Amount</th></tr></thead><tbody>${(rows || []).map(r => `<tr><td>${escapeHtml(r[0])}</td><td>${escapeHtml(r[1])}</td></tr>`).join("")}</tbody></table></div>`;
}

function stepsTableHtml(steps) {
  return `<div class="table-wrap"><table class="practical-table steps-table"><thead><tr><th>Step</th><th>What to do</th></tr></thead><tbody>${(steps || []).map((s, i) => `<tr><td>${i + 1}</td><td>${escapeHtml(s)}</td></tr>`).join("")}</tbody></table></div>`;
}

function cleanSpeechText(value) {
  return String(value ?? "")
    .replace(/\s+/g, " ")
    .replace(/[•*_#]/g, "")
    .trim();
}

let currentAudio = null;
let currentAudioUrl = null;

function stopCurrentAudio() {
  if (currentAudio) {
    currentAudio.pause();
    currentAudio.currentTime = 0;
    currentAudio = null;
  }

  if (currentAudioUrl) {
    URL.revokeObjectURL(currentAudioUrl);
    currentAudioUrl = null;
  }

  if ("speechSynthesis" in window) {
    window.speechSynthesis.cancel();
  }
}

function fallbackSpeak(text) {
  if (!("speechSynthesis" in window)) {
    voiceStatus.textContent = "Audio playback is not supported in this browser.";
    return;
  }

  window.speechSynthesis.cancel();

  const utterance = new SpeechSynthesisUtterance(text);
  utterance.lang = "en-IN";
  utterance.rate = 0.94;

  const voices = window.speechSynthesis.getVoices();

  const preferred =
    voices.find(v => /en-IN/i.test(v.lang)) ||
    voices.find(v => /en-GB/i.test(v.lang)) ||
    voices.find(v => /en/i.test(v.lang));

  if (preferred) {
    utterance.voice = preferred;
  }

  utterance.onstart = () => {
    voiceStatus.textContent = "Using browser voice fallback.";
  };

  utterance.onend = () => {
    voiceStatus.textContent = "Speech completed.";
  };

  utterance.onerror = () => {
    voiceStatus.textContent = "Voice playback failed.";
  };

  window.speechSynthesis.speak(utterance);
}

async function speakProcedure(steps) {
  const speech = (steps || [])
    .map((s, i) => `Step ${i + 1}. ${s}`)
    .join(" ");

  if (!speech.trim()) return;

  const spokenText = cleanSpeechText(speech);

  stopCurrentAudio();
  voiceStatus.textContent = "Generating Tarika's voice...";

  try {
    const response = await fetch("/api/speech", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        text: spokenText
      })
    });

    if (!response.ok) {
      let message = "Gnani speech generation failed.";

      try {
        const error = await response.json();
        message = error.error || message;
      } catch (_) {}

      throw new Error(message);
    }

    const audioBlob = await response.blob();

    if (!audioBlob.size) {
      throw new Error("Gnani returned an empty audio file.");
    }

    currentAudioUrl = URL.createObjectURL(audioBlob);
    currentAudio = new Audio(currentAudioUrl);

    currentAudio.onended = () => {
      if (currentAudioUrl) {
        URL.revokeObjectURL(currentAudioUrl);
        currentAudioUrl = null;
      }

      currentAudio = null;
      voiceStatus.textContent = "Speech completed.";
    };

    currentAudio.onerror = () => {
      if (currentAudioUrl) {
        URL.revokeObjectURL(currentAudioUrl);
        currentAudioUrl = null;
      }

      currentAudio = null;
      voiceStatus.textContent = "Could not play Gnani audio.";
    };

    await currentAudio.play();

    voiceStatus.textContent = "NUVETH is speaking with Tarika.";

  } catch (error) {
    console.error("Tarika voice error:", error);
    voiceStatus.textContent = error.message;
  }
}

function renderAnswer(d) {
  answer.classList.remove("hidden");

  if (!d.matched) {
    answer.innerHTML = `
      <p class="eyebrow">PRACTICAL LIBRARY</p>
      <h2>${escapeHtml(d.title || "Choose a practical")}</h2>
      <p>${escapeHtml(d.aim || "")}</p>
      <p>${escapeHtml(d.source_note || "")}</p>
    `;
    return;
  }

  const steps = d.steps || [];

  answer.innerHTML = `
    <p class="eyebrow">PRACTICAL NOTES</p>
    <div class="answer-toolbar">
      <div>
        <h2>${escapeHtml(d.title)}</h2>
        <p class="test-name">${escapeHtml(d.test)}</p>
      </div>
    </div>

    <h3>AIM</h3>
    <p>${escapeHtml(d.aim)}</p>

    <h3>PRINCIPLE</h3>
    <p>${escapeHtml(d.principle)}</p>

    <h3>COMPONENTS AND QUANTITIES</h3>
    ${tableHtml(d.components)}

    <h3>HOW TO PERFORM THE TEST</h3>
    ${stepsTableHtml(steps)}

    <h3>EXPECTED OBSERVATION</h3>
    <p>${escapeHtml(d.observation)}</p>

    <h3>INFERENCE</h3>
    <p>${escapeHtml(d.inference)}</p>

    <h3>IMPORTANT EQUATION</h3>
    <p class="equation">${escapeHtml(d.equation)}</p>

    <h3>PRECAUTIONS</h3>
    ${listHtml(d.precautions)}

    <p class="answer-source">${escapeHtml(d.source_note || "")}</p>
  `;

  answer.scrollIntoView({
    behavior: "smooth",
    block: "start"
  });

  speakProcedure(
    d.speech_steps?.length ? d.speech_steps : steps
  );
}

async function askNUVETH(text) {
  const q = (text || question.value).trim();

  if (!q) {
    voiceStatus.textContent = "Please type or speak a chemistry question first.";
    question.focus();
    return;
  }

  askBtn.disabled = true;
  askBtn.textContent = "Preparing notes...";

  stopCurrentAudio();

  voiceStatus.textContent = "Finding the matching practical test...";

  try {
    const response = await fetch("/api/ask", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        question: q
      })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "Request failed");
    }

    renderAnswer(data);

  } catch (error) {
    answer.classList.remove("hidden");

    answer.innerHTML = `
      <p class="eyebrow">CONNECTION MESSAGE</p>
      <h2>We couldn't load those notes</h2>
      <p>${escapeHtml(error.message)}. Please try again.</p>
    `;

    voiceStatus.textContent = "Please try again.";

  } finally {
    askBtn.disabled = false;
    askBtn.innerHTML = 'Ask NUVETH <span>→</span>';
  }
}

askBtn.addEventListener("click", () => askNUVETH());

question.addEventListener("keydown", e => {
  if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) {
    askNUVETH();
  }
});

document.querySelectorAll(".topic").forEach(btn => {
  btn.addEventListener("click", () => {
    question.value = `Give me practical notes and the procedure for ${btn.dataset.topic}.`;
    question.focus();
  });
});

document.querySelectorAll(".example").forEach(btn => {
  btn.addEventListener("click", () => {
    question.value = btn.dataset.question;
    question.focus();
  });
});

// Browser speech recognition
const SpeechRecognition =
  window.SpeechRecognition ||
  window.webkitSpeechRecognition;

if (SpeechRecognition) {
  const recognition = new SpeechRecognition();

  recognition.lang = "en-IN";
  recognition.interimResults = false;
  recognition.maxAlternatives = 1;

  recognition.onstart = () => {
    voiceStatus.textContent = "Listening... speak the name of a practical test.";
    micBtn.innerHTML = '<span class="mic-icon">🎙</span> Listening...';
  };

  recognition.onresult = event => {
    question.value = event.results[0][0].transcript;

    voiceStatus.textContent =
      "Voice captured. Review your question, then press Ask NUVETH.";

    question.focus();
  };

  recognition.onerror = event => {
    voiceStatus.textContent =
      `Microphone unavailable (${event.error}). You can type instead.`;

    micBtn.innerHTML = '<span class="mic-icon">🎙</span> Speak';
  };

  recognition.onend = () => {
    micBtn.innerHTML = '<span class="mic-icon">🎙</span> Speak';
  };

  micBtn.addEventListener("click", () => {
    try {
      recognition.start();
    } catch (_) {
      voiceStatus.textContent = "Please wait a moment and try again.";
    }
  });

} else {
  micBtn.disabled = true;
  micBtn.title = "Speech recognition is not supported in this browser.";
  voiceStatus.textContent =
    "Voice input is best supported in Chrome. You can type too.";
}
