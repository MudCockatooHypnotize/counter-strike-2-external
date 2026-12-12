"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'ESP': 'ESP for Counter-Strike 2.',
    'Triggerbot': 'Triggerbot for Counter-Strike 2. Mark jvpf.',
    'Aimbot': 'Counter-Strike 2 entry called Aimbot.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# e52e-262b
