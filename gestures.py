# Gesture detection module
import math
from .config import MP_HANDS


class GestureDetector:
    """Handles gesture recognition from hand landmarks"""
    
    def __init__(self):
        self.mp_hands = MP_HANDS
    
    def detect_gesture(self, hand_landmarks, threshold_pinch=0.05):
        """
        Detect gesture from hand landmarks
        
        Returns: "Casting", "Pinch", "Fist", or "None"
        """
        landmarks = hand_landmarks.landmark
        
        # Get key points
        wrist = landmarks[self.mp_hands.HandLandmark.WRIST]
        thumb_tip = landmarks[self.mp_hands.HandLandmark.THUMB_TIP]
        index_tip = landmarks[self.mp_hands.HandLandmark.INDEX_FINGER_TIP]
        middle_tip = landmarks[self.mp_hands.HandLandmark.MIDDLE_FINGER_TIP]
        ring_tip = landmarks[self.mp_hands.HandLandmark.RING_FINGER_TIP]
        pinky_tip = landmarks[self.mp_hands.HandLandmark.PINKY_TIP]
        
        # Get MCP joints (base of fingers)
        index_mcp = landmarks[self.mp_hands.HandLandmark.INDEX_FINGER_MCP]
        middle_mcp = landmarks[self.mp_hands.HandLandmark.MIDDLE_FINGER_MCP]
        ring_mcp = landmarks[self.mp_hands.HandLandmark.RING_FINGER_MCP]
        pinky_mcp = landmarks[self.mp_hands.HandLandmark.PINKY_MCP]
        
        def distance(p1, p2):
            return math.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2 + (p1.z - p2.z)**2)
        
        # Check for pinch gesture (thumb + index close)
        pinch_dist = distance(thumb_tip, index_tip)
        if pinch_dist < threshold_pinch:
            return "Pinch"
        
        # Check for fist (all fingers close to palm)
        fist_check = all([
            distance(index_tip, wrist) < distance(index_mcp, wrist) * 1.2,
            distance(middle_tip, wrist) < distance(middle_mcp, wrist) * 1.2,
            distance(ring_tip, wrist) < distance(ring_mcp, wrist) * 1.2,
            distance(pinky_tip, wrist) < distance(pinky_mcp, wrist) * 1.2
        ])
        if fist_check:
            return "Fist"
        
        # Check finger spread
        finger_spread = (
            distance(index_tip, middle_tip) +
            distance(middle_tip, ring_tip) +
            distance(ring_tip, pinky_tip)
        ) / 3
        
        # Check if fingers are extended
        fingers_extended = all([
            distance(index_tip, wrist) > distance(index_mcp, wrist),
            distance(middle_tip, wrist) > distance(middle_mcp, wrist),
            distance(ring_tip, wrist) > distance(ring_mcp, wrist),
            distance(pinky_tip, wrist) > distance(pinky_mcp, wrist)
        ])
        
        if finger_spread > 0.06 and fingers_extended:
            return "Casting"
        
        return "None"
