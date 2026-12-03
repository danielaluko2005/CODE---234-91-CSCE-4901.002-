// R4 Alert Sonification
// Each severity has its own sound, so a blind or low-vision user can tell
// how serious an event is without seeing the screen.
//   normal  = 1 long, low beep
//   unusual = 2 medium beeps
//   threat  = 3 short, high, fast beeps
const SEVERITY_TONES = {
    normal: { frequency: 400, beeps: 1, beepSeconds: 0.3 },
    unusual: { frequency: 650, beeps: 2, beepSeconds: 0.18 },
    threat: { frequency: 900, beeps: 3, beepSeconds: 0.1 }
};

const GAP_SECONDS = 0.08;

let audioContext = null;

function playSeverityTone(severity, volume) {
    const tone = SEVERITY_TONES[severity];
    if (!tone || volume <= 0) {
        return;
    }

    // Browsers block sound until the user clicks something,
    // so the audio context is created on the first click, not on page load.
    if (!audioContext) {
        audioContext = new AudioContext();
    }
    if (audioContext.state === "suspended") {
        audioContext.resume();
    }

    const startTime = audioContext.currentTime;

    for (let i = 0; i < tone.beeps; i++) {
        const beepStart = startTime + i * (tone.beepSeconds + GAP_SECONDS);
        const beepEnd = beepStart + tone.beepSeconds;

        const oscillator = audioContext.createOscillator();
        const gain = audioContext.createGain();

        oscillator.type = "sine";
        oscillator.frequency.value = tone.frequency;

        // Fade each beep out so it does not end with a click
        gain.gain.setValueAtTime(volume, beepStart);
        gain.gain.exponentialRampToValueAtTime(0.001, beepEnd);

        oscillator.connect(gain);
        gain.connect(audioContext.destination);
        oscillator.start(beepStart);
        oscillator.stop(beepEnd);
    }
}
