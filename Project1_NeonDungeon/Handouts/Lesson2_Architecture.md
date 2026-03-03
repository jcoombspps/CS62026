# Mission Guide 2: Neon Dungeon - The Architect
**Focus**: Procedural Room Placement

## Objective
Write a script that creates a line of random rooms when the game starts.

## Tasks
1. **Create a Room Prefab**: Make a simple 10x10 square prefab.
2. **Dungeon Generator Script**:
   - Create a `List<Vector2>` to store positions.
   - Use a `for` loop to run 5-10 times.
   - Inside the loop, pick a random direction (Up, Down, Left, Right).
   - `Instantiate` the room prefab at the new position.
3. **Research Challenge**: How do you prevent two rooms from spawning in the exact same spot? (Hint: Check if the list `Contains` the position).

## Customize Your Flavor
- **Environment**: Use [Tilemaps](https://docs.unity3d.com/Manual/class-Tilemap.html) to design a room look.
- **Find Assets**: Look for "2D Dungeon Tileset" or "Cyberpunk Interior" assets to make your procedurally generated rooms feel like a real place.

## Help & Research (Unity 6)
- [Procedural Generation Best Practices](https://unity.com/resources/procedural-generation-best-practices)
- [Unity 6: Enhanced Tile Palette Features](https://docs.unity3d.com/Manual/Tilemap-TilePalette.html)

## Checklist
- [ ] Multiple rooms spawn instantly on Play.
- [ ] Your rooms look like a specific environment (Dungeon, Space, etc.)
- [ ] Rooms are spaced out enough to not overlap weirdly.
