# Main shield system module
import cv2
import math
import time
from .config import MP_HANDS, SHIELD_RADIUS, MIN_RADIUS, MAX_RADIUS, EFFECT_TIMER_INCREMENT
from .gestures import GestureDetector
from .visualizer import ShieldVisualizer
from .effects import EffectsEngine
from .ui import UIRenderer


class DoctorStrangeShield:
    """Main Doctor Strange Shield System - Core Logic"""
    
    def __init__(self):
        # Initialize MediaPipe Hands
        self.mp_hands = MP_HANDS
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5
        )
        
        # Initialize sub-systems
        self.gesture_detector = GestureDetector()
        self.visualizer = ShieldVisualizer(SHIELD_RADIUS)
        self.effects_engine = EffectsEngine(SHIELD_RADIUS)
        self.ui_renderer = UIRenderer()
        
        # Shield properties
        self.shield_radius = SHIELD_RADIUS
        self.min_radius = MIN_RADIUS
        self.max_radius = MAX_RADIUS
        
        # Gesture tracking
        self.current_gesture = "Ready for Mystic Arts"
        self.shield_active = False
        self.shield_type = "seraphim"  # seraphim, cyttorak, vishanti
        
        # Effect timing
        self.effect_timer = 0
        
        # Performance tracking
        self.frame_count = 0
        self.fps = 0
        self.fps_time = time.time()
        
        # Hand tracking
        self.prev_hand_positions = {}
        self.portal_active = False
        self.portal_center = None
    
    def process_frame(self, frame):
        """Process frame with all Dr. Strange effects"""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        
        # Update timers
        self.effect_timer += EFFECT_TIMER_INCREMENT
        self.visualizer.effect_timer = self.effect_timer
        self.effects_engine.effect_timer = self.effect_timer
        self.frame_count += 1
        
        # Calculate FPS
        if self.frame_count % 10 == 0:
            current_time = time.time()
            self.fps = 10 / (current_time - self.fps_time)
            self.fps_time = current_time
        
        casting_hands_count = 0
        hand_positions = []
        gestures = []
        
        if results.multi_hand_landmarks:
            for idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
                # Detect gesture
                gesture = self.gesture_detector.detect_gesture(hand_landmarks)
                gestures.append(gesture)
                
                # Get palm center
                wrist = hand_landmarks.landmark[self.mp_hands.HandLandmark.WRIST]
                middle_mcp = hand_landmarks.landmark[self.mp_hands.HandLandmark.MIDDLE_FINGER_MCP]
                
                palm_x = int((wrist.x + middle_mcp.x) / 2 * frame.shape[1])
                palm_y = int((wrist.y + middle_mcp.y) / 2 * frame.shape[0])
                hand_positions.append((palm_x, palm_y))
                
                # Check for quick movement (impact effect)
                if idx in self.prev_hand_positions:
                    prev_x, prev_y = self.prev_hand_positions[idx]
                    movement = math.sqrt((palm_x - prev_x)**2 + (palm_y - prev_y)**2)
                    if movement > 50:
                        self.effects_engine.create_impact_ripple((palm_x, palm_y))
                
                self.prev_hand_positions[idx] = (palm_x, palm_y)
                
                # Handle gestures
                if gesture == "Pinch":
                    # Cycle shield type
                    shield_types = ["seraphim", "cyttorak", "vishanti"]
                    current_idx = shield_types.index(self.shield_type)
                    self.shield_type = shield_types[(current_idx + 1) % len(shield_types)]
                elif gesture == "Fist":
                    # Dismiss shield
                    self.shield_active = False
                    self.current_gesture = "Shield Dismissed"
                elif gesture == "Casting":
                    casting_hands_count += 1
                    self.visualizer.create_dr_strange_shield((palm_x, palm_y), frame, hand_landmarks)
        
        # Two-hand portal effect
        if len(hand_positions) == 2 and gestures.count("Casting") == 2:
            self.portal_active, self.portal_center = self.effects_engine.create_portal_effect(
                hand_positions[0], hand_positions[1], frame
            )
        else:
            self.portal_active = False
        
        # Update gesture status
        if casting_hands_count == 1:
            self.shield_active = True
            self.current_gesture = "Single Hand Casting"
        elif casting_hands_count >= 2:
            self.shield_active = True
            self.current_gesture = "Dual Hand Casting"
        elif "Fist" not in gestures:
            self.shield_active = False
            self.current_gesture = "Ready for Mystic Arts"
        
        # Draw impact ripples
        self.effects_engine.draw_impact_ripples(frame)
        
        # Update UI renderer state
        self.ui_renderer.fps = self.fps
        self.ui_renderer.shield_active = self.shield_active
        self.ui_renderer.current_gesture = self.current_gesture
        self.ui_renderer.shield_type = self.shield_type
        self.ui_renderer.portal_active = self.portal_active
        
        # Draw UI
        self.ui_renderer.draw_mystical_ui(frame)
        
        return frame
    
    def set_shield_radius(self, radius):
        """Set shield radius with bounds checking"""
        self.shield_radius = max(self.min_radius, min(self.max_radius, radius))
        self.visualizer.shield_radius = self.shield_radius
        self.effects_engine.shield_radius = self.shield_radius
