# Can intention replace a trip to the phone?

Measure the entire interaction from the moment an agent offers a choice until the correct result is visible. A decoder can win a classification benchmark and still lose to a keyboard in daily use.

## Experiment 01 · Establish the baseline

Mock four completed jobs with four read-only views each. Randomize the requested view, keep the layout fixed and repeat each choice five times per input method. Compare a phone, a keyboard shortcut and the candidate interface. Rotate method order across sessions. Include setup, corrections, fatigue and interruptions. Ask whether the user could stay in position and keep both hands occupied.

Start by replaying the same decisions through the [simulator](../examples/desk.py). Then build a timed local menu. Reserve a separate block where the user reads, talks, drinks water, plays guitar or looks away without intending any commands. A balanced prompted test cannot measure accidental activation during ordinary work.

## Experiment 02 · Movement without wearables

Estimate head rotation relative to a comfortable neutral pose. First plot the trace while turning, nodding and reading across two monitors. Derive thresholds from a calibration block. Require a stable excursion and a return to neutral before counting another turn. Compare against a physical switch. Start with a keyboard arm and cancel so navigation errors can be studied separately.

Try gaze for highlighting, a deliberate gesture for selection and an audible cue for feedback. Test glasses, low light, camera loss and a second face entering the frame. Compare camera estimates with an inertial sensor on headphones. A gaze estimate, an EOG signal from eye movements and head pose are distinct measurements.

## Experiment 03 · Thought-only selection

Start offline with [PhysioNet EEG Motor Movement/Imagery](https://physionet.org/content/eegmmidb/1.0.0/). For one participant use runs 4, 8 and 12 for imagined left vs right fist movements. Check the run-specific T1/T2 labels. Other runs assign those codes to different tasks.

1. Plot channels around C3, Cz and C4. Inspect the time course and spectra around each cue.
2. Compare band power with common spatial patterns (CSP) plus linear discriminant analysis. Start with 8–30 Hz and a fixed post-cue window. Fit spatial filters, scaling and the classifier on training runs only.
3. Rotate the held-out run. Compare with shuffled training labels and report every fold. Repeat over participants without selecting only the strongest.
4. Add rest and rejection. Test continuous replay, then separate days with fresh placement. Check eye and muscle channels where available, randomize cue mappings and test without visible prompts. If accuracy disappears with artifact controls, record that finding.
5. Investigate attention-based selection such as P300 as a separate, stimulus-driven alternative. Keep spontaneous intent, prompted imagery and responses to external stimuli separate in reports.

A prompted left/right result alone says nothing about recognizing a freely chosen sentence. [Sabi's preview](https://mind.sabi.com/) motivates studying how a model can use context. [MindEye](https://medarc-ai.github.io/mindeye/) illustrates visual reconstruction using fMRI. Neither provides a benchmark for this menu.

## Experiment 04 · Muscle signals and silent speech

Run two independent studies. For wrist surface EMG compare a small pinch, an extension and rest. For silent articulation start with two deliberately mouthed commands plus idle. Expand to “next”, “back”, “show” and “cancel” only after the first pair generalizes. Try Portuguese and English in separate blocks if useful.

Record prompted silent articulation, ordinary speech, swallowing, chewing, smiling and quiet reading as distinct conditions. Keep purely imagined speech as its own exploratory condition. Exclude microphone input from the decoder. Compare simple windowed RMS and waveform length features with a temporal model on identical splits. Hold out an entire session after sensor replacement. Test whether cue timing alone predicts the label.

## Experiment 05 · Combine channels

Compare the best single channel against gaze plus wrist confirmation and against silent speech plus context. Remove one input at a time. Repeat with deliberately wrong agent suggestions. Report how often context overrides the intended choice. A language model may rank options before a menu opens. Freeze the ordering during selection.

## Evidence to publish

| Measure | Calculation |
| --- | --- |
| Successful tasks | Correct final choices divided by all requests, including missed requests |
| False activations | Unrequested arms and confirmations separately, per idle hour |
| Response time | Median and 95th percentile from prompt to correct preview, with failures counted separately |
| Effort | Setup minutes, retries, phone reaches and discomfort rating after each block |
| Robustness | Per-day confusion matrix including idle and rejected inputs, plus missing signal time |

Proposed first milestone for **preview only** — at least 18 of 20 correct tasks on each of three separate days and zero unintended confirmations in three logged idle hours. Report the actual exposure. Even zero events in three hours leaves an approximate 95% upper bound of one event per hour under a Poisson model. This is far too weak to authorize consequential actions.

For each run publish a sanitized summary with commit, dataset version, equipment, sampling rate, placement, split, thresholds, counts, timing, failure examples and next decision. Keep overlapping windows from one trial together. Freeze thresholds before the test. If a simpler input is faster and more comfortable, retain it as the everyday option while research continues.
