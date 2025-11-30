# Package initialization
from .config import *
from .gestures import GestureDetector
from .visualizer import ShieldVisualizer
from .effects import EffectsEngine
from .ui import UIRenderer
from .shield import DoctorStrangeShield

__all__ = [
    'GestureDetector',
    'ShieldVisualizer',
    'EffectsEngine',
    'UIRenderer',
    'DoctorStrangeShield',
    'COLOR_PALETTE',
]
