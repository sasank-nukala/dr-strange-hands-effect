# UI rendering module
import cv2
from .config import COLOR_PALETTE


class UIRenderer:
    """Handles UI rendering and display information"""
    
    def __init__(self):
        self.fps = 0
        self.shield_active = False
        self.current_gesture = "Ready for Mystic Arts"
        self.shield_type = "seraphim"
        self.portal_active = False
    
    def get_color(self, color_type='primary'):
        """Get color from fixed palette"""
        return COLOR_PALETTE.get(color_type, COLOR_PALETTE['primary'])
    
    def draw_mystical_ui(self, frame):
        """Draw Dr. Strange themed UI with information"""
        h, w = frame.shape[:2]
        
        # Mystical UI background
        overlay = frame.copy()
        cv2.rectangle(overlay, (8, 8), (550, 160), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Add decorative border
        cv2.rectangle(frame, (5, 5), (553, 163), self.get_color('primary'), 2)
        
        # Dr. Strange themed text - Status
        status_color = self.get_color('primary') if self.shield_active else (200, 200, 255)
        status_text = f"Mystic Arts: {self.current_gesture}"
        
        cv2.putText(frame, status_text, (20, 35), 
                   cv2.FONT_HERSHEY_DUPLEX, 0.7, status_color, 1)
        
        # FPS display
        cv2.putText(frame, f"FPS: {int(self.fps)}", (20, 60), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
        
        if self.shield_active:
            # Shield type
            shield_text = f"Shield: {self.shield_type.upper()}"
            cv2.putText(frame, shield_text, (20, 110), 
                       cv2.FONT_HERSHEY_DUPLEX, 0.6, self.get_color('secondary'), 1)
            
            if self.portal_active:
                cv2.putText(frame, "PORTAL ACTIVE", (20, 135), 
                           cv2.FONT_HERSHEY_DUPLEX, 0.7, (0, 255, 255), 2)
        else:
            cv2.putText(frame, "Controls: +/- Size | S Screenshot | Q Exit", (20, 110), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (150, 150, 150), 1)
            cv2.putText(frame, "Pinch=Shield Type | Fist=Dismiss | Cast=Open Hands", (20, 135), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (150, 150, 150), 1)
