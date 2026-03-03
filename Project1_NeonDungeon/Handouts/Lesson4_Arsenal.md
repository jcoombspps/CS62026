# Mission Guide 4: Neon Dungeon - The Arsenal
**Focus**: ScriptableObjects (Data)

## Objective
Create a flexible system for pickable items (Health, Speed, etc.) using ScriptableObjects.

## Tasks
1. **Data Template**:
   - Create a C# script that inherits from `ScriptableObject`.
   - Add variables for `icon`, `speedBoost`, and `healthGain`.
2. **Unity Setup**:
   - In the Project window, Right-Click -> Create -> NeonDungeon -> Powerup.
   - Create three different power-ups (e.g., "Soda," "Boots," "Armor").
3. **Research Challenge**: Why is it better to store item data in a ScriptableObject instead of hardcoding it into a "Item" script?

## Customize Your Flavor
- **Item Icons**: Find or draw 16x16 icons for your power-ups.
- **The Polish**: Add a sound effect or particle burst when the player picks up an item.

## Help & Research (Unity 6)
- [Scriptable Objects in Unity 6: The Basics](https://www.youtube.com/watch?v=Fh31GytsXMX)
- [Unity 6 Manual: ScriptableObject](https://docs.unity3d.com/6000.0/Documentation/Manual/class-ScriptableObject.html)

## Checklist
- [ ] You have 3 unique .asset files in your folder.
- [ ] Items have unique icons that fit your game's theme.
- [ ] The script uses `[CreateAssetMenu]` correctly.
