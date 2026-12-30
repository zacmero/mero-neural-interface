"""Replay discrete input events against a mock agent menu. No live outputs."""
import sys

MENU = ("Show summary", "Show diff", "Show tests", "Read explanation")


def replay(events, trace=True):
    selected = None  # None means disarmed. Index zero is a valid selection.
    previews = []
    for event in events:
        before = selected
        action = "-"
        if event == "arm" and selected is None:
            selected = 0
        elif event == "next" and selected is not None:
            selected = (selected + 1) % len(MENU)
        elif event == "confirm" and selected is not None:
            action = MENU[selected]
            previews.append(action)
            selected = None
        else:
            # Unknown input, cancel, timeout or lost signal clears the menu.
            selected = None
        if trace:
            print(f"{event:10} {before!s:4} -> {selected!s:4}  preview={action}")
    return previews


def test():
    cases = {
        "arm next confirm": ["Show diff"],
        "next confirm": [],
        "arm next cancel confirm": [],
        "arm timeout confirm": [],
        "arm lost confirm": [],
        "arm unknown confirm": [],
        "arm confirm confirm": ["Show summary"],
        "arm next next next next confirm": ["Show summary"],
    }
    for sequence, expected in cases.items():
        actual = replay(sequence.split(), trace=False)
        if actual != expected:
            raise AssertionError((sequence, expected, actual))
    print(f"{len(cases)} checks passed")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        test()
    elif len(sys.argv) == 1:
        print("Try: python3 examples/desk.py arm next confirm")
    else:
        replay(sys.argv[1:])
