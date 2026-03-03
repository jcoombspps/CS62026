# Lesson Overview Template: Lesson 1 The Explorer

**Objective**: Create a top-down player character that moves in response to WASD or Arrow keys. This is the foundation of your roguelite adventure!

**Students will be successful when**:

- [ ] Player moves up, down, left, right.
- [ ] Player has a unique sprite/visual from your research.
- [ ] Rigidbody `Gravity Scale` is confirmed as 0.

&nbsp;

&nbsp;

## 🛠️ Mission Steps

&nbsp;

### 1. Setup the Sprite
Create a simple square or circle in your Unity scene to represent your player. Name it "Player".

&nbsp;

### 2. Add Physics
We need the Unity physics engine to handle movement, but without gravity pulling our player "down" off the screen.

- Attach a `Rigidbody2D` component to your Player.
- Set `Gravity Scale` to 0.

&nbsp;

### 3. C# Scripting: The Brains
Create a new script called `PlayerMovement`.

- **Input**: Use `Input.GetAxisRaw("Horizontal")` and `Input.GetAxisRaw("Vertical")` to capture key presses.
- **Physics Update**: Apply movement using `rb.velocity` inside the `FixedUpdate` method for the smoothest results.

&nbsp;

> [!TIP]
> **Research Challenge**: How do you make the player move at a consistent speed even when moving diagonally? (Hint: Look up "Vector normalization").

&nbsp;

&nbsp;

## 🎨 Customize Your Flavor
Don't settle for a boring square! Make this game your own.

- **The Theme**: Is your player a neon-lit hacker? A dungeon crawler? A lost soul?
- **The Assets**: Browse the [Unity Asset Store](https://assetstore.unity.com/) or [itch.io](https://itch.io/game-assets/free/tag-2d) for a "Top-Down Character" sprite. Swap your square for this asset today!

&nbsp;

&nbsp;

## 📚 Help & Research (Unity 6)
- [Unity 6: Top-Down Movement (Video)](https://www.youtube.com/watch?v=knEknQAHYdL)
- [Handling 2D Movement in Unity 6](https://unity.com/blog/2d-character-controller-unity-input-system)
