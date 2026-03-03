# Lesson Overview Template: Lesson 2 The Architect

**Objective**: Write a script that creates a unique, randomized layout of rooms every time the game starts. No two runs should be the same!

**Students will be successful when**:

- [ ] Multiple rooms spawn instantly on Play.
- [ ] Your rooms look like a specific environment (Dungeon, Space, etc.).
- [ ] Rooms are spaced out enough to not overlap weirdly.

&nbsp;

&nbsp;

## 🛠️ Mission Steps

&nbsp;

### 1. Create a Room Prefab
Design a small environment (e.g., 10x10 units) and save it as a Prefab. This will be the building block of your dungeon.

&nbsp;

### 2. Dungeon Generator Script
Create a script called `DungeonGenerator`.
- Create a `List<Vector2>` to store positions.
- Use a `for` loop to run 5-10 times.
- Inside the loop, pick a random direction (Up, Down, Left, Right).
- `Instantiate` the room prefab at the new position.

&nbsp;

> [!TIP]
> **Research Challenge**: How do you prevent two rooms from spawning in the exact same spot? (Hint: Check if the list `Contains` the position).

&nbsp;

&nbsp;

## 🎨 Customize Your Flavor
- **Environment**: Use [Tilemaps](https://docs.unity3d.com/Manual/class-Tilemap.html) to design a room look.
- **Find Assets**: Look for "2D Dungeon Tileset" or "Cyberpunk Interior" assets to make your procedurally generated rooms feel like a real place.

&nbsp;

&nbsp;

## 📚 Help & Research (Unity 6)
- [Procedural Generation Best Practices](https://unity.com/resources/procedural-generation-best-practices)
- [Unity 6: Enhanced Tile Palette Features](https://docs.unity3d.com/Manual/Tilemap-TilePalette.html)
