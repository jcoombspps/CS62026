# Assignment: Neon Dungeon - Checkpoint 1

**Due**: Mar 13, 2026

---

## 🏁 Overview
Congratulations on completing the first phase of the Neon Dungeon project! This checkpoint ensures your core game architecture—movement, generation, and AI—is solid before we move into polish and submission.

---

## 🛠️ Technical Requirements
Your project must demonstrate the following features:

1.  **Procedural Layout**: A script that spawns at least 5 rooms instantly upon pressing Play, without strange overlaps.
2.  **Responsive Movement**: A player character that move smoothly (top-down) using Unity's physics system (`Rigidbody2D`).
3.  **Detection Logic**: At least one enemy type that switches from an `Idle` state to a `Chase` state when the player gets close.
4.  **Visual Data**: Use of a `ScriptableObject` to define data for at least one object (like a power-up) in your scene.

---

## 📤 Submission Instructions
Please submit the following items to this assignment:

1.  **Project Build**: A zip file containing your standalone build (Windows/Mac) or a link to your WebGL build if hosted.
2.  **Gameplay Preview**: A short (30-second) video recording showing:
    *   The dungeon generating at the start.
    *   The player moving through multiple rooms.
    *   An enemy noticing and chasing the player.
3.  **Code Archive**: A zip of your `Scripts` folder.

---

## 📝 Mission Log (Reflection)
In the text submission box, answer the following:
*   What was the most challenging logic puzzle you solved in these first 4 missions?
*   What "Flavor" or theme did you choose for your game, and how did you reflect that in your assets?

---

## 📊 Grading Rubric (Brief)
| Criteria | Proficient (Full Credit) | Developing (Partial) |
| :--- | :--- | :--- |
| **Generation** | 5+ rooms spawn with no overlaps. | Rooms spawn but overlap or are < 5. |
| **Movement** | Smooth WASD movement; no jitter. | Movement is clunky or lacks physics. |
| **AI Logic** | State machine works (Idle -> Chase). | AI exists but state logic is broken. |
| **Data Usage** | ScriptableObjects used correctly. | Hardcoded data instead of SOs. |
