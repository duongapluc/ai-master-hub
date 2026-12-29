"""Geometry and review cases shared by the Blender builder and verifier."""

from dataclasses import dataclass

ENTRANCE = (17.4, 92, .08)
HALL_ORIGIN = (91, 92, 0)
TRENCH = (65, 85)
BRIDGE = ((-4.2, 4.2), TRENCH)
SAFE_AREAS = {
    "entrance": (-24, 24, 0, 14),
    "phase": (-24, -6, 14, 48),
    "anchor": (6, 24, 14, 48),
    "confluence": (-24, 24, 48, 65),
    "exit": (-24, 24, 85, 110),
    "grotto": (24, 43, 19, 41),
}
CP2_PADS = ((-2.8, 96), (2.8, 96))
FRAMES = {
    "Approach from CP1": 1,
    "Phase reads, Anchor inspects": 56,
    "Wrong valve, warning": 84,
    "Steam vents, both stay safe": 103,
    "Retry on the same floor": 126,
    "Both operate the cooling circuit": 157,
    "Basalt crossing stabilizes": 204,
    "Phase reaches CP2 first": 239,
    "Both players confirm CP2": 280,
}
SYMBOLS = ("diamond", "circle", "triangle")


@dataclass(frozen=True)
class Layout:
    """Review presets. Index is the zero-based valve position in the gallery."""

    valve_symbols: tuple[str, str, str]
    meters: tuple[str, str, str]
    chord: str


LAYOUTS = (
    Layout(("diamond", "circle", "triangle"), ("normal", "high", "normal"), "triangle"),
    Layout(("triangle", "diamond", "circle"), ("high", "normal", "normal"), "circle"),
    Layout(("circle", "triangle", "diamond"), ("normal", "normal", "high"), "circle"),
)


def valve_is_ready(layout, valve, phase_scanned, coolant_held):
    if not phase_scanned or not coolant_held or valve not in range(3):
        return False
    return layout.valve_symbols[valve] == layout.chord and layout.meters[valve] == "normal"


def cp2_is_ready(bridge_locked, phase_here, anchor_here, phase_alive, anchor_alive, same_attempt):
    return all((bridge_locked, phase_here, anchor_here, phase_alive, anchor_alive, same_attempt))
