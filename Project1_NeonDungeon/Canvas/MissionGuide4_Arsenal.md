# Lesson Overview Template: Lesson 4 The Arsenal

**Objective**: Create a flexible system for pickable items (Health, Speed, Armor) using **ScriptableObjects**.

**Students will be successful when**:

- [ ] You have 3 unique `.asset` files in your project folder.
- [ ] Items have unique icons that fit your game's theme.
- [ ] The script allows you to edit item stats directly in the Inspector.

&nbsp;

&nbsp;

## 🛠️ Mission Steps

&nbsp;

### 1. The Data Template
Create a C# script template that inherits from `ScriptableObject`.
- Add variables for `icon`, `speedBoost`, and `healthGain`.
- Use the `[CreateAssetMenu]` attribute.

&nbsp;

### 2. Creating Items
In your Project window, create at least three different power-up assets (e.g., "Soda," "Boots," "Armor").

&nbsp;

> [!TIP]
> **Research Challenge**: Why is it better to store item data in a ScriptableObject instead of hardcoding it into a "Item" script?

&nbsp;

&nbsp;

## 🎨 Customize Your Flavor
- **Item Icons**: Find or draw 16x16 icons for your power-ups.
- **The Polish**: Add a sound effect or particle burst when the player picks up an item.

&nbsp;

&nbsp;

## 📚 Help & Research (Unity 6)
- [Scriptable Objects in Unity 6: The Basics](https://www.youtube.com/watch?v=Fh31GytsXMX)
- [Unity 6 Manual: ScriptableObject](https://docs.unity3d.com/6000.0/Documentation/Manual/class-ScriptableObject.html)
