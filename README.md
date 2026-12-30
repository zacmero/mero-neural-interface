# Mero Neural Interface

**Control computers, agents and physical devices through thought, subtle movement and silent speech.**

I want to stay at my desk, hear that a job finished, and ask for the diff without reaching for my phone. Eventually I want to do that by thinking the command alone. A reliable tiny gesture or silently articulated word would already change how I work.

MNI is a personal research project by Zac Mero. It should work with different agents, operating systems and devices. The first target is a Linux desktop. The longer-term question is how little physical effort a person can use while retaining deliberate control.

## Try the first interaction

Python 3.9+ and a terminal are enough. From the repository root run

```sh
python3 examples/desk.py arm next confirm
python3 examples/desk.py next confirm
python3 examples/desk.py arm next cancel confirm
python3 examples/desk.py --test
```

The first sequence previews **Show diff**. The others should produce no preview. The script prints each state transition so you can see exactly where a command gets rejected. It simulates discrete inputs and has no connection to a real agent, sensor or device.

## Three ways to give the same command

| Input | First experiment | What would make it worth using? |
| --- | --- | --- |
| Thought alone | Distinguish imagined left and right hand movements from scalp EEG, then introduce rest | Works across days without visible movement, including long periods of doing nothing |
| Movement | Navigate with head turns, wrist muscle activity or an inertial sensor | Less effort than reaching for a shortcut while playing guitar or working |
| Subvocalization | Recognize a few silently articulated words from muscle activity | Keeps working after the sensors are removed and put back on |

Explore gaze, eye movements, accessible switches, voice and audio feedback as complementary channels. A person should be able to use one channel alone or combine them. Looking at a button should never authorize it.

## Why start with a menu?

A coding agent already knows which job finished. It can offer four useful choices. Selecting one of four equally likely options carries two bits of information. Detecting **when** the user intends to select anything is a separate problem. Measure both.

A second use case is a musician with both hands occupied. Select a take, mark a section or bring up a waveform without breaking posture. A third is a desk light controlled through a simulator before any live hardware is connected.

## Research map

- [Experiments and evidence](docs/research.md) covers the hypotheses, datasets, controls and criteria for moving forward.
- [Architecture and code plan](docs/architecture.md) follows one decision from a sensor to a device adapter.
- [Gear and software bench](docs/bench.md) lists what to try before buying anything and what to verify before choosing hardware.
- [Desktop simulator](examples/desk.py) is the reference interaction for future adapters.

**Current scope** — a simulator and research plan. No human decoding results yet. Free-form thought transcription remains an open question. Keep raw biological recordings, video, personal calibration files and agent transcripts out of this public repository.
