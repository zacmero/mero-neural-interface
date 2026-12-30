# From a signal to a deliberate action

Only the discrete menu replay exists today. The following is the design for a local prototype.

```mermaid
flowchart TD
    A[Camera or wearable] --> B[Timestamp and check signal]
    R[Recorded test stream] --> B
    B --> C[Extract features and score candidates]
    C --> D{Fresh and unambiguous?}
    D -->|No| E[Abstain or disarm]
    D -->|Yes| F[Menu state machine]
    F --> G[Preview selection]
    G --> H{Allowed for this target?}
    H -->|No| E
    H -->|Yes| I[Local adapter]
    I --> J[Visible or audible receipt]
```

## Walk through a decision

An agent offers job 42, menu revision 7. The user arms the menu. A head turn advances to “Show diff”. A held turn produces one event. A separate confirmation previews the diff for job 42. If job 43 takes focus, invalidate the old selection before accepting another event.

A proposed event between a decoder and the menu might look like this. Values are illustrative.

```json
{"v":1,"session":"demo","seq":18,"source":"head_pose","at_ms":4120,"event":"next","score":0.91,"quality":"ok","target":"job-42","revision":7}
```

- Use monotonic time relative to the session start. Timestamp acquisition and receipt separately. Track gaps and clock offset for multiple devices.
- Treat scores as model-specific until calibrated. Reject unknown sources, stale events, mismatched revisions and duplicate sequence numbers. Agree on a maximum age per input from measured latency.
- Require release before a second gesture. A real timer must expire the menu even if no frames arrive. The simulator receives timeout as an explicit token.
- Make cancel available through an independent physical key. On disconnect, ambiguity or restart, clear the selection. Never replay queued actions after reconnecting.

## Build order

1. **Python replay** — extend the simulator with a virtual clock and JSON Lines fixtures. Test a held turn, reordered packets, clock expiry, a changed job and competing sensors. Verify zero duplicate previews.
2. **Desktop overlay** — display the fixed menu and current state. Add optional earcons for arm, selection and cancel. Run camera decoding locally and discard frames after feature extraction.
3. **Read-only adapters** — use a mock coding agent first, then a local job viewer, a music session marker preview and a virtual lamp. Map fixed action IDs to handlers. Keep shell strings and generated commands out of the event format.
4. **Device integration** — consider a local socket with user-only permissions for Linux and an authenticated bridge for remote devices. Restrict each adapter to named capabilities. Require an independent manual approval for external messages, writes, purchases or consequential physical actions. Keep hazardous equipment outside the prototype.
5. **Profile before porting** — keep Python for training. If sustained capture drops frames or adds measurable lag, prototype a bounded Rust ring buffer and compare event traces against Python using identical recordings.

## Data boundaries

Keep raw samples local and ephemeral by default. Use synthetic fixtures for public tests. Store opt-in research sessions outside the checkout with a deletion date. Obtain explicit permission before collecting anyone else's signals. Send an agent only the selected action and target. A score, a face image or a neural recording is unnecessary for showing a diff.
