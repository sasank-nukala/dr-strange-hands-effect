#!/usr/bin/env python3
# Main entry point for Dr. Strange Shield Application

import cv2
import time
from . import DoctorStrangeShield


def main():
    """Main application loop"""
    # Initialize Dr. Strange shield system
    shield = DoctorStrangeShield()
    
    # Initialize webcam
    cap = cv2.VideoCapture(0)
    cap.set(3, 1280)  # Width
    cap.set(4, 720)   # Height
    
    print("=" * 70)
    print("DOCTOR STRANGE MYSTIC ARTS SHIELD - MODULAR EDITION")
    print("=" * 70)
    print("🎭 GESTURES:")
    print("   • Open palms = Cast shield")
    print("   • Pinch (thumb+index) = Change shield type")
    print("   • Fist = Dismiss shield")
    print("   • Two hands close = Portal effect")
    print("   • Quick movement = Impact ripples")
    print("\n⌨️  KEYBOARD CONTROLS:")
    print("   • + = Increase shield size")
    print("   • - = Decrease shield size")
    print("   • S = Save screenshot")
    print("   • Q = Exit")
    print("=" * 70)
    
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Failed to grab frame")
                break
            
            # Flip for mirror view
            frame = cv2.flip(frame, 1)
            
            # Process with Dr. Strange effects
            output_frame = shield.process_frame(frame)
            
            # Display
            cv2.imshow('Doctor Strange Mystic Arts Shield', output_frame)
            
            # Handle keyboard input
            key = cv2.waitKey(1) & 0xFF
            
            if key == ord('q'):
                print("Returning to normal reality...")
                break
            elif key == ord('+') or key == ord('='):
                new_radius = shield.shield_radius + 20
                shield.set_shield_radius(new_radius)
                print(f"Shield radius increased to {shield.shield_radius}")
            elif key == ord('-') or key == ord('_'):
                new_radius = shield.shield_radius - 20
                shield.set_shield_radius(new_radius)
                print(f"Shield radius decreased to {shield.shield_radius}")
            elif key == ord('s'):
                filename = f"dr_strange_shield_{int(time.time())}.png"
                cv2.imwrite(filename, output_frame)
                print(f"Screenshot saved: {filename}")
                
    except KeyboardInterrupt:
        print("\nInterrupted by user")
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()
    finally:
        cap.release()
        cv2.destroyAllWindows()
        print("Mystic arts session ended.")


if __name__ == "__main__":
    main()
