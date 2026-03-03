# Mission Guide 1: Neon Dungeon - The Explorer
**Focus**: Player Movement & Input

## Objective
Create a top-down player character that moves in response to WASD or Arrow keys.

## Tasks
1. **Setup the Sprite**: Create a simple square or circle to represent the player.
2. **Add Physics**: Attach a `Rigidbody2D` and set `Gravity Scale` to 0.
3. **C# Scripting**:
   - Use `Input.GetAxisRaw("Horizontal")` and `Input.GetAxisRaw("Vertical")` to get movement values.
   - Use `rb.velocity` in `FixedUpdate` to move the player.
4. **Research Challenge**: How do you make the player move at a consistent speed even when moving diagonally?

## Customize Your Flavor
Don't settle for a boring square! 
- **The Theme**: Is your player a neon-lit hacker? A dungeon crawler? A lost soul?
- **The Asset**: Browse the [Unity Asset Store](https://assetstore.unity.com/) or [itch.io](https://itch.io/game-assets/free/tag-2d) for a "Top-Down Character" sprite. Swap your square for this asset today!

## Help & Research (Unity 6)
- [Unity 6: Top-Down Movement (Video)](https://www.youtube.com/watch?v=knEknQAHYdL)
- [New Input System Manual](https://docs.unity3d.com/Packages/com.unity.inputsystem@1.7/manual/index.html)
- [Handling 2D Movement in Unity 6](https://unity.com/blog/2d-character-controller-unity-input-system)

## Checklist
- [ ] Player moves up, down, left, right.
- [ ] Player has a unique sprite/visual from your research.
- [ ] Rigidbody `Gravity Scale` is confirmed as 0.
