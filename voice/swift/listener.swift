import Speech
import AVFoundation

// Seconds of silence that mark the end of a phrase
let silenceDelay = 1.5

func log(_ message: String) {
    FileHandle.standardError.write("\(message)\n".data(using: .utf8)!)
}

guard let recognizer = SFSpeechRecognizer(locale: Locale(identifier: "en-US")) else {
    log("Speech recognizer is not available")
    exit(1)
}

let audioEngine = AVAudioEngine()
var request: SFSpeechAudioBufferRecognitionRequest?
var task: SFSpeechRecognitionTask?
var silenceTimer: DispatchWorkItem?
var lastText = ""
var session = 0   // attempt number, used to ignore callbacks from old tasks

func startListening() {
    session += 1
    let currentSession = session
    lastText = ""

    let newRequest = SFSpeechAudioBufferRecognitionRequest()
    newRequest.shouldReportPartialResults = true
    request = newRequest

    let inputNode = audioEngine.inputNode
    let format = inputNode.outputFormat(forBus: 0)
    inputNode.installTap(onBus: 0, bufferSize: 1024, format: format) { buffer, _ in
        newRequest.append(buffer)
    }

    do {
        audioEngine.prepare()
        try audioEngine.start()
        log("Listening...")
    } catch {
        log("Audio engine failed: \(error)")
        exit(1)
    }

    task = recognizer.recognitionTask(with: newRequest) { result, error in
        DispatchQueue.main.async {
            guard currentSession == session else { return }

            if let result = result {
                let text = result.bestTranscription.formattedString

                // The text changed, so the user is still speaking: restart the countdown
                if !text.isEmpty && text != lastText {
                    lastText = text
                    restartSilenceTimer()
                }

                if result.isFinal {
                    finishPhrase()
                    return
                }
            }

            if let error = error {
                if lastText.isEmpty {
                    // For example, a long silence: just start listening again
                    log("Recognition restarted: \(error.localizedDescription)")
                    stopListening()
                    DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) {
                        startListening()
                    }
                } else {
                    finishPhrase()
                }
            }
        }
    }
}

func restartSilenceTimer() {
    silenceTimer?.cancel()
    let timer = DispatchWorkItem { finishPhrase() }
    silenceTimer = timer
    DispatchQueue.main.asyncAfter(deadline: .now() + silenceDelay, execute: timer)
}

func stopListening() {
    session += 1
    silenceTimer?.cancel()
    audioEngine.stop()
    audioEngine.inputNode.removeTap(onBus: 0)
    request?.endAudio()
    task?.cancel()
    request = nil
    task = nil
}

func finishPhrase() {
    let phrase = lastText
    stopListening()

    if phrase.isEmpty {
        startListening()
        return
    }

    // Send the phrase to Python
    FileHandle.standardOutput.write("\(phrase)\n".data(using: .utf8)!)

    // Stay quiet until Python says FRIDAY has finished speaking
    DispatchQueue.global().async {
        let signal = readLine()
        DispatchQueue.main.async {
            if signal == nil { exit(0) }
            startListening()
        }
    }
}

SFSpeechRecognizer.requestAuthorization { status in
    guard status == .authorized else {
        log("Speech recognition is not allowed")
        exit(1)
    }

    AVCaptureDevice.requestAccess(for: .audio) { granted in
        guard granted else {
            log("Microphone access denied")
            exit(1)
        }
        DispatchQueue.main.async { startListening() }
    }
}

RunLoop.main.run()