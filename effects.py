# Special effects module
import cv2
import math
from .config import COLOR_PALETTE


class EffectsEngine:
    """Manages special effects like impact ripples and portals"""
    
    def __init__(self, shield_radius):
        self.shield_radius = shield_radius
        self.impact_ripples = []
        self.effect_timer = 0
    
    def get_color(self, color_type='primary'):
        """Get color from fixed palette"""
        return COLOR_PALETTE.get(color_type, COLOR_PALETTE['primary'])
    
    def create_impact_ripple(self, center):
        """Create impact ripple effect"""
        self.impact_ripples.append({
            'center': center,
            'radius': 0,
            'max_radius': self.shield_radius * 1.5,
            'life': 30
        })
    
    def draw_impact_ripples(self, frame):
        """Draw impact ripple effects"""
        for ripple in list(self.impact_ripples):
            ripple['radius'] += 15
            ripple['life'] -= 1
            
            if ripple['life'] <= 0 or ripple['radius'] > ripple['max_radius']:
                self.impact_ripples.remove(ripple)
                continue
            
            alpha = ripple['life'] / 30.0
            color = tuple(int(c * alpha) for c in self.get_color('primary'))
            cv2.circle(frame, ripple['center'], int(ripple['radius']), color, 3)
    
    def create_portal_effect(self, hand1_pos, hand2_pos, frame, threshold=200):
        """Create portal between two hands"""
        x1, y1 = hand1_pos
        x2, y2 = hand2_pos
        
        # Portal center
        center_x = (x1 + x2) // 2
        center_y = (y1 + y2) // 2
        
        # Distance between hands
        dist = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
        
        if dist < threshold:  # Hands close enough
            # Draw portal rings
            for i in range(5):
                radius = int(50 + i * 20 + 10 * math.sin(self.effect_timer * 3 + i))
                alpha = 1.0 - (i * 0.15)
                color = tuple(int(c * alpha) for c in self.get_color('core'))
                cv2.circle(frame, (center_x, center_y), radius, color, 2)
            
            # Draw connecting lines
            cv2.line(frame, hand1_pos, (center_x, center_y), self.get_color('primary'), 2)
            cv2.line(frame, hand2_pos, (center_x, center_y), self.get_color('primary'), 2)
            
            return True, (center_x, center_y)
        
        return False, None
