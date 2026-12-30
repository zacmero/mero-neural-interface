# Software and gear bench

## Start with what is already on the desk

| Question | Starting point | First artifact |
| --- | --- | --- |
| Can head motion replace a key? | Webcam and [MediaPipe Face Landmarker for Python](https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker/python) | Plot relative head angle and mark false turns during normal reading |
| Can we debug without a board? | [BrainFlow](https://brainflow.readthedocs.io/en/stable/index.html) synthetic board | Count samples, inject a gap and verify that the menu disarms |
| Can we distinguish imagined movements? | [MNE-Python CSP example](https://mne.tools/stable/auto_examples/decoding/decoding_csp_eeg.html) and [PhysioNet](https://physionet.org/content/eegmmidb/1.0.0/) | Reproduce the tutorial, then switch to the specific left/right runs in the [protocol](research.md) |
| Can muscle signals carry words? | [Gaddy and Klein's silent speech code](https://github.com/dgaddy/silent_speech) | Inspect the alignment between EMG and speech and identify which inputs are needed at inference |

Use separate Python environments for camera and signal processing experiments. Record working versions and model hashes after the first successful run. Check data and code licenses before redistribution.

## Hardware candidates to investigate

These are comparison points, not a tested shopping list. Buy only when an offline experiment leaves a specific question unanswered.

| Candidate | What to verify before spending | Reason to defer |
| --- | --- | --- |
| Existing webcam or laptop camera | Frame timestamps, low-light tracking, CPU load on Linux | Start here if available |
| Six-axis IMU on headphones with an ESP32 | Orientation drift, packet loss, battery life and comfort | Compare only if the camera loses tracking |
| Wrist or forearm surface EMG research kit | Raw multichannel export, actual bandwidth, repeatable fit, Linux streaming | Gesture labels alone prevent independent decoder training |
| [OpenBCI Cyton](https://docs.openbci.com/Cyton/CytonSpecs/) with suitable electrodes | Coverage around sensorimotor cortex, reference, per-channel rates, consumables and supported acquisition software | A fixed frontal headset may miss the sites required for motor imagery |
| EOG or dedicated eye tracker | Calibration drift, eyewear, screen geometry and separate confirmation input | Test coarse pointing first |
| Specialized facial EMG system | Explicit manufacturer support for intended sites, synchronized channels and trained setup | Borrow through a lab before committing to custom hardware |

For each quote record the date, country, landed cost in BRL, accessories, replacement electrodes, software fees, return policy and whether recordings remain accessible without a cloud account. Request a sample export and test the parser before ordering. Check if the stream exposes raw samples or a smoothed envelope. Match sampling rate and filtering to the specific experiment.

Use purpose-built body-connected acquisition equipment following manufacturer instructions. Keep hobby microcontrollers on the motion or simulator side. Do not connect electrodes directly to an ESP32, a computer or improvised mains-powered electronics. Seek qualified supervision for facial sensing. This project excludes electrical stimulation.

## Designs worth studying

- [MIT AlterEgo](https://news.mit.edu/2018/computer-system-transcribes-words-users-speak-silently-0404) pairs silent articulation with private audio feedback. Try closing the loop with headphones before building a wearable.
- [Wrist neuromotor interface research, Nature](https://www.nature.com/articles/s41586-025-09255-w) motivates comparing a general gesture decoder against personal calibration. Measure the benefit per minute of calibration.
- [Sabi BrainLLM](https://mind.sabi.com/about) raises a useful evaluation question. How much does a model learn from the recording versus the prompt? Run a context-only baseline and repeat with shuffled signals.
- [MindEye](https://medarc-ai.github.io/mindeye/) suggests separating retrieval from generation. Score the selected action ID before letting a language model explain it.

**First bench session** — run the simulator, write down the four actions you actually request most often, then collect a timing baseline with the phone and keyboard. That gives every later prototype a meaningful comparison.
