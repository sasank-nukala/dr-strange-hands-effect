# Dr. Strange Shield - Modular Architecture

## Project Structure

The application has been refactored into a clean, modular architecture for better organization and maintainability.

### Directory Layout

```
dr_strange_shield_app/
├── __init__.py          # Package initialization
├── config.py            # Configuration constants
├── gestures.py          # Gesture detection logic
├── visualizer.py        # Visual effects rendering
├── effects.py           # Special effects (ripples, portals)
├── ui.py                # UI rendering and display
└── shield.py            # Main shield system logic
```

### File Descriptions

#### `config.py`
- MediaPipe configuration constants
- Shield properties and thresholds
- All magic numbers organized in one place

#### `gestures.py`
- `GestureDetector` class for recognizing hand gestures
- Detects: Casting, Pinch, Fist gestures
- Independent of visual rendering

#### `visualizer.py`
- `ShieldVisualizer` class for all visual effects
- Methods for creating:
  - Eye of Agamotto (6-pointed star)
  - Rotating mandalas
  - Energy tendrils from fingers
  - Central sling ring core

#### `effects.py`
- `EffectsEngine` class for dynamic effects
- Impact ripples from hand movements
- Portal effects between two hands
- Effect timing and lifecycle management

#### `ui.py`
- `UIRenderer` class for display information
- Status text, FPS counter, shield info
- Control hints for users
- Fixed color theme display

#### `shield.py`
- `DoctorStrangeShield` main system class
- Coordinates all sub-systems
- Frame processing pipeline
- Hand and gesture tracking

### Running the Application

```bash
python main_shield.py
```

### Keyboard Controls

- **+** = Increase shield size
- **-** = Decrease shield size
- **S** = Save screenshot
- **Q** = Exit

### Hand Gestures

- **Open palms** = Cast shield
- **Pinch (thumb+index)** = Change shield type (Seraphim, Cyttorak, Vishanti)
- **Fist** = Dismiss shield
- **Two hands close** = Portal effect
- **Quick movement** = Impact ripples

### Benefits of Modular Design

1. **Separation of Concerns** - Each module has a single responsibility
2. **Reusability** - Sub-components can be used independently
3. **Maintainability** - Easy to locate and update specific features
4. **Testability** - Individual modules can be tested in isolation
5. **Scalability** - Easy to add new effects or features
6. **Clarity** - Code organization makes functionality obvious

### Development Notes

- All color constants are in `config.py` for easy updates
- Sub-systems are loosely coupled through the main `DoctorStrangeShield` class
- Effect timing is centralized and propagated to sub-systems
- UI state is managed by `UIRenderer` and updated from main logic
