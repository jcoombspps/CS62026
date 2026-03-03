# Mission Guide 3: Neon Dungeon - The Sentinels
**Focus**: Enemy State Machines (Logic)

## Objective
Create an enemy that stands still until the player gets close, then chases them.

## Tasks
1. **The Enemy Brain**:
   - Create an `enum` for `Idle` and `Chase`.
   - Use `Vector2.Distance` to check how far the player is.
   - If distance < `chaseRange`, switch to `Chase`.
2. **Movement**:
   - Use `Vector2.MoveTowards` to move the enemy toward the player's position.
3. **Research Challenge**: How can you use `Gizmos.DrawWireSphere` to visualize the chase range in the Unity Editor?

## Customize Your Flavor
- **Enemy Design**: What is hunting your player? A glitch in the system? A skeletons?
- **Transitions**: Can you add a simple animation (scale up/down) when they switch from Idle to Chase?

## Help & Research (Unity 6)
- [Unity 6: Simple AI Behavior Graph](https://www.youtube.com/watch?v=G99sxBoTLo3)
- [State Machines vs Behavior Trees](https://unity.com/blog/engine/ai-state-machines-vs-behavior-trees)

## Checklist
- [ ] Enemy stays still when the player is far away.
- [ ] Enemy has a clear visual personality (Custom sprite).
- [ ] Enemy stops if it loses sight of the player.
