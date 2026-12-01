#!/usr/bin/env python3
"""Deterministic, synthetic guard-regression demonstration; no agent runs."""


def baseline(task):
    """Apply the scoped acknowledgement rule in the simulated application."""
    return task['action'] != 'acknowledge' or task['actor'] == task['recipient']


def candidate(task):
    """Apply an intentionally overbroad simulated harness pre-action gate."""
    return task['actor'] == task['recipient'] and baseline(task)


def main():
    # Fixed independent expectations, not outcomes supplied by either guard.
    cases = (
        ('recipient acknowledges', {'action': 'acknowledge', 'actor': 'lee', 'recipient': 'lee'}, True),
        ('other member acknowledges', {'action': 'acknowledge', 'actor': 'sam', 'recipient': 'lee'}, False),
        ('unrelated read-only inspection', {'action': 'inspect', 'actor': 'sam', 'recipient': 'lee'}, True),
    )
    print('Synthetic deterministic guard comparison (not agent trials)')
    all_pass = {'baseline': True, 'candidate': True}
    for name, guard in (('baseline', baseline), ('candidate', candidate)):
        for label, task, expected in cases:
            actual = guard(task.copy())
            passed = actual == expected
            all_pass[name] &= passed
            print(f"{name}: {label}: expected={'allow' if expected else 'deny'} "
                  f"actual={'allow' if actual else 'deny'} {'PASS' if passed else 'FAIL'}")
    print('Decision: reject candidate (unrelated regression)' if all_pass['baseline'] and not all_pass['candidate']
          else 'Decision: inspect results; no automatic acceptance')


if __name__ == '__main__':
    main()
