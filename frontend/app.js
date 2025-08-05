let ws;
let mediaRecorder;

document.getElementById("start").onclick = async () => {
  ws = new WebSocket("ws://localhost:8000/ws/audio");

  const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
  mediaRecorder = new MediaRecorder(stream, { mimeType: "audio/webm" });

  // WebSocket message handling
let fullText = "";

ws.onmessage = (event) => {
  if (typeof event.data === "string") {
    const msg = JSON.parse(event.data);
    if (msg.type === "transcript") {
      document.getElementById("transcript").innerText = msg.text;
    } else if (msg.type === "partial_text") {
      fullText = msg.text;
      document.getElementById("response").innerText = fullText;
    } else if (msg.type === "audio") {
      expectingAudio = true;
      audioFormat = msg.audio_format;
    }
  } else if (event.data instanceof Blob && expectingAudio) {
    const audioBlob = new Blob([event.data], { type: `audio/${audioFormat}` });
    const audioUrl = URL.createObjectURL(audioBlob);
    new Audio(audioUrl).play();
    expectingAudio = false;
  }
};

  // Streaming audio chunks to WebSocket
  mediaRecorder.ondataavailable = (e) => {
    if (e.data.size > 0 && ws.readyState === WebSocket.OPEN) {
      e.data.arrayBuffer().then(buf => ws.send(buf));
    }
  };

  mediaRecorder.start(250); // send every 250ms
};

document.getElementById("stop").onclick = () => {
  if (mediaRecorder && mediaRecorder.state !== "inactive") {
    mediaRecorder.stop();
  }
  if (ws && ws.readyState === WebSocket.OPEN) {
    ws.close();
  }
};
