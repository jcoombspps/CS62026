# Lesson Overview Template: Lesson 3 The Sentinels

**Objective**: Create an intelligent enemy that stands guard until the player approaches, then begins a relentless chase.

**Students will be successful when**:

- [ ] Enemy stays still when the player is far away.
- [ ] Enemy has a clear visual personality (Custom sprite).
- [ ] Enemy stops or returns to idle if it loses the player.

&nbsp;

&nbsp;

## 🛠️ Mission Steps

&nbsp;

### 1. The Enemy Brain
Create an `EnemyAI` script using a **State Machine** pattern.
- **States**: Use an `enum` to define `Idle` and `Chase`.
- **Detection**: Use `Vector2.Distance` to calculate how far the player is from the enemy.
- **Switching**: If the player enters the `chaseRange`, change the state to `Chase`.

&nbsp;

### 2. Movement
When in the `Chase` state, use `Vector2.MoveTowards` to glide the enemy toward the player's current position.

&nbsp;

> [!TIP]
> **Research Challenge**: How can you use `Gizmos.DrawWireSphere` to visualize the chase range in the Unity Editor?

&nbsp;

&nbsp;

## 🎨 Customize Your Flavor
- **Enemy Design**: What is hunting your player? A glitch in the system? A skeletons?
- **Transitions**: Can you add a simple animation (scale up/down) when they switch from Idle to Chase?

&nbsp;

&nbsp;

## 📚 Help & Research (Unity 6)
- [Unity 6: Simple AI Behavior Graph](https://www.youtube.com/watch?v=G99sxBoTLo3)
- [State Machines vs Behavior Trees](https://unity.com/blog/engine/ai-state-machines-vs-behavior-trees)
