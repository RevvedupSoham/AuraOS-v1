# AuraOS  
### Gesture-first Desktop Interaction System for Windows 11

AuraOS is a gesture-first interaction layer built on top of Windows 11 that allows users to control cursor movement, clicking, and scrolling using natural hand gestures.

Unlike demo-style gesture projects, AuraOS focuses on **intent-aware interaction**, **fatigue reduction**, and **phone-like gesture behavior** to create a usable, predictable desktop experience.


## Motivation

Traditional desktop interaction is heavily mouse-dependent and not designed for touchless or accessibility-first use cases.

While gesture control exists, most implementations:
- Rely on raw movement instead of intent
- Feel gimmicky or unpredictable
- Cause fatigue due to large motion requirements

AuraOS was built to explore:
- How gestures can feel *natural* on a desktop
- How intent, context, and action can be separated cleanly
- How mobile-style interaction principles translate to PCs


## Core Features

- Cursor control using index finger tracking  
- Pinch gesture for mouse click  
- Two-finger phone-style scrolling  
- Proper scroll release with inertia (no accidental scrolling)  
- Reduced active area mapping to minimize hand fatigue  
- Intent-based gesture resolution (not raw movement)  


## Architecture Overview

AuraOS follows a modular pipeline:

1. **Gesture Input Layer**  
   - Hand tracking using OpenCV and MediaPipe

2. **Gesture Interpretation**  
   - Landmark analysis
   - Gesture grammar and confidence checks

3. **Intent Resolution**  
   - Determines whether the gesture targets cursor, scroll, or system action

4. **Action Engine**  
   - Executes OS-level actions using Windows APIs

5. **Context & Rules Layer**  
   - Handles modes, profiles, and gesture rules

This separation allows AuraOS to scale cleanly into future versions.



## Tech Stack

- Python  
- OpenCV  
- MediaPipe  
- PyAutoGUI  
- NumPy  


## How to Run

1. Clone the repository
2. Install dependencies  
   ```bash
   pip install opencv-python mediapipe pyautogui numpy


## Roadmap

- AuraOS v2: Two-hand interaction
- Gesture-based window management
- Focus modes and productivity layers
- Custom gesture profiles