using UnityEngine;

public class EnemyAI : MonoBehaviour
{
    public enum EnemyState { Idle, Chase, Attack }
    
    [Header("State Settings")]
    public EnemyState currentState = EnemyState.Idle;
    public float chaseRange = 5f;
    public float attackRange = 1f;
    public float moveSpeed = 2f;

    private Transform player;

    void Start()
    {
        // Simple player finding logic
        GameObject p = GameObject.FindGameObjectWithTag("Player");
        if (p != null) player = p.transform;
    }

    void Update()
    {
        if (player == null) return;

        float distance = Vector2.Distance(transform.position, player.position);

        // State Transitions
        if (distance <= attackRange)
        {
            currentState = EnemyState.Attack;
        }
        else if (distance <= chaseRange)
        {
            currentState = EnemyState.Chase;
        }
        else
        {
            currentState = EnemyState.Idle;
        }

        // Logic based on state
        switch (currentState)
        {
            case EnemyState.Chase:
                ChasePlayer();
                break;
            case EnemyState.Attack:
                // Attack logic (e.g., debug log or cooldown)
                break;
        }
    }

    void ChasePlayer()
    {
        Vector2 direction = (player.position - transform.position).normalized;
        transform.position = Vector2.MoveTowards(transform.position, player.position, moveSpeed * Time.deltaTime);
    }
}
