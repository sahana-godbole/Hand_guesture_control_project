def detect_gesture(total_fingers):

    gestures = {
        0: "Fist",
        1: "One",
        2: "Two",
        3: "Three",
        4: "Four",
        5: "Open Hand"
    }

    return gestures.get(total_fingers, "Unknown")