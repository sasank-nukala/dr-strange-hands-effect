# Configuration constants for Dr. Strange Shield
import mediapipe as mp

# MediaPipe configuration
MP_HANDS = mp.solutions.hands
MP_DRAW = mp.solutions.drawing_utils

# Shield properties
SHIELD_RADIUS = 220
MIN_RADIUS = 100
MAX_RADIUS = 400

# Color palette - Classic Gold theme (fixed)
COLOR_PALETTE = {
    'primary': (255, 215, 0),      # Gold
    'secondary': (0, 191, 255),    # Deep Sky Blue
    'accent': (138, 43, 226),      # Blue Violet
    'core': (255, 165, 0)          # Orange
}

# Gesture thresholds
PINCH_DISTANCE_THRESHOLD = 0.05
MOVEMENT_THRESHOLD = 50
PORTAL_DISTANCE_THRESHOLD = 200

# Effect timing
EFFECT_TIMER_INCREMENT = 0.05

# Portal effect
PORTAL_RINGS_COUNT = 5
PORTAL_BASE_RADIUS = 50
PORTAL_RING_SPACING = 20

# Impact ripple
IMPACT_RIPPLE_INCREMENT = 15
IMPACT_RIPPLE_MAX_MULTIPLIER = 1.5
IMPACT_RIPPLE_LIFE = 30
