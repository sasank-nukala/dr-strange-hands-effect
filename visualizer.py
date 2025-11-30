# Visual effects module
import cv2
import math
import numpy as np
from .config import COLOR_PALETTE


class ShieldVisualizer:
    """Handles all visual effects and rendering for the shield"""
    
    def __init__(self, shield_radius):
        self.shield_radius = shield_radius
        self.effect_timer = 0
    
    def get_color(self, color_type='primary'):
        """Get color from fixed palette"""
        return COLOR_PALETTE.get(color_type, COLOR_PALETTE['primary'])
    
    def create_eye_of_agamotto(self, center, frame):
        """Create the iconic Eye of Agamotto effect with 6-pointed star"""
        x, y = center
        time_factor = self.effect_timer * 2
        
        # Outer circle with glow
        for r in range(self.shield_radius, self.shield_radius - 15, -3):
            alpha = (self.shield_radius - r) / 15.0
            color = tuple(int(c * alpha) for c in self.get_color('primary'))
            cv2.circle(frame, (x, y), r, color, 2)
        
        # Inner rotating 6-pointed star
        star_radius = self.shield_radius - 40
        
        # First triangle (pointing up)
        triangle1_points = []
        for i in range(3):
            angle = time_factor + i * (2 * math.pi / 3)
            px = x + int(star_radius * math.cos(angle))
            py = y + int(star_radius * math.sin(angle))
            triangle1_points.append([px, py])
        
        # Second triangle (pointing down) - rotated 60 degrees
        triangle2_points = []
        for i in range(3):
            angle = time_factor + math.pi + i * (2 * math.pi / 3)
            px = x + int(star_radius * math.cos(angle))
            py = y + int(star_radius * math.sin(angle))
            triangle2_points.append([px, py])
        
        # Draw both triangles to form 6-pointed star
        triangle1_cnt = np.array(triangle1_points)
        triangle2_cnt = np.array(triangle2_points)
        
        cv2.drawContours(frame, [triangle1_cnt], 0, self.get_color('primary'), 2)
        cv2.drawContours(frame, [triangle2_cnt], 0, self.get_color('secondary'), 2)
        
        # Add glowing vertices at all 6 points
        for px, py in triangle1_points + triangle2_points:
            cv2.circle(frame, (px, py), 5, (255, 255, 255), -1)
            cv2.circle(frame, (px, py), 8, self.get_color('primary'), 1)
    
    def create_mandalas(self, center, frame):
        """Create multiple rotating mandalas"""
        x, y = center
        time_factor = self.effect_timer
        
        # Multiple rotating mandalas at different scales
        mandala_scales = [0.7, 0.9, 1.1]
        
        for scale in mandala_scales:
            radius = int(self.shield_radius * scale)
            rotation_speed = 1.5 if scale == 0.9 else 1.0
            
            # Draw segmented mandala
            segments = 16
            for i in range(segments):
                angle1 = i * (2 * math.pi / segments) + time_factor * rotation_speed
                angle2 = (i + 1) * (2 * math.pi / segments) + time_factor * rotation_speed
                
                # Alternate colors
                if i % 2 == 0:
                    color = self.get_color('secondary')
                else:
                    color = self.get_color('accent')
                
                # Draw mandala segments
                thickness = 3 if scale == 0.9 else 2
                cv2.ellipse(frame, (x, y), (radius, radius), 0,
                           math.degrees(angle1), math.degrees(angle2), color, thickness)
    
    def create_energy_tendrils(self, hand_landmarks, center, frame):
        """Create energy tendrils flowing from fingers to shield"""
        landmarks = hand_landmarks.landmark
        h, w = frame.shape[:2]
        x, y = center
        
        # Finger tips
        finger_tips = [
            self.shield_radius.mp_hands.HandLandmark.THUMB_TIP if hasattr(self.shield_radius, 'mp_hands') else 4,
            5,  # INDEX_FINGER_TIP
            8,  # MIDDLE_FINGER_TIP
            12, # RING_FINGER_TIP
            16  # PINKY_TIP
        ]
        
        for i, tip_idx in enumerate(finger_tips):
            try:
                landmark = landmarks[tip_idx]
                tip_x = int(landmark.x * w)
                tip_y = int(landmark.y * h)
                
                # Shield edge point for this finger
                angle = math.atan2(tip_y - y, tip_x - x)
                shield_x = x + int(self.shield_radius * math.cos(angle))
                shield_y = y + int(self.shield_radius * math.sin(angle))
                
                # Create curved energy tendrils
                control_x = (tip_x + x) // 2
                control_y = (tip_y + y) // 2 - 40
                
                # Draw Bezier curve
                points = []
                for t in np.linspace(0, 1, 8):
                    # Quadratic Bezier curve
                    bx = int((1-t)**2 * tip_x + 2*(1-t)*t * control_x + t**2 * shield_x)
                    by = int((1-t)**2 * tip_y + 2*(1-t)*t * control_y + t**2 * shield_y)
                    points.append((bx, by))
                
                # Draw the tendril curve
                for j in range(len(points) - 1):
                    intensity = math.sin(self.effect_timer * 3 + i + j * 0.3) * 0.5 + 0.5
                    color = tuple(int(c * intensity) for c in self.get_color('primary'))
                    thickness = max(1, int(2 * intensity))
                    cv2.line(frame, points[j], points[j+1], color, thickness)
            except:
                pass
    
    def create_sling_ring_core(self, center, frame):
        """Create the central sling ring portal effect"""
        x, y = center
        time_factor = self.effect_timer * 3
        
        # Pulsating central portal
        pulse = abs(math.sin(time_factor)) * 0.5 + 0.5
        portal_radius = int(30 * pulse)
        
        # Portal core
        for r in range(portal_radius, 0, -4):
            alpha = r / portal_radius
            if r > portal_radius * 0.7:
                color = tuple(int(c * alpha) for c in self.get_color('core'))
            elif r > portal_radius * 0.4:
                color = tuple(int(c * alpha) for c in self.get_color('primary'))
            else:
                color = tuple(int(c * alpha) for c in (255, 255, 255))
            cv2.circle(frame, (x, y), r, color, -1)
    
    def create_dr_strange_shield(self, center, frame, hand_landmarks):
        """Create complete Doctor Strange shield with all effects"""
        x, y = center
        
        # Create multiple rotating mandalas
        self.create_mandalas((x, y), frame)
        
        # Create Eye of Agamotto effect
        self.create_eye_of_agamotto((x, y), frame)
        
        # Create energy tendrils from fingers
        self.create_energy_tendrils(hand_landmarks, (x, y), frame)
        
        # Add central energy core
        self.create_sling_ring_core((x, y), frame)
