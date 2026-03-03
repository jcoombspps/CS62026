using System.Collections.Generic;
using UnityEngine;

public class DungeonGenerator : MonoBehaviour
{
    [Header("Generation Settings")]
    public GameObject roomPrefab;
    public int numRooms = 10;
    public float roomOffset = 20f; // Distance between rooms

    private List<Vector2> roomPositions = new List<Vector2>();

    void Start()
    {
        GenerateDungeon();
    }

    void GenerateDungeon()
    {
        Vector2 currentPos = Vector2.zero;
        roomPositions.Add(currentPos);
        Instantiate(roomPrefab, currentPos, Quaternion.identity, transform);

        for (int i = 1; i < numRooms; i++)
        {
            currentPos = GetRandomNeighbor(currentPos);
            // Don't overlap rooms
            while (roomPositions.Contains(currentPos))
            {
                currentPos = GetRandomNeighbor(currentPos);
            }
            
            roomPositions.Add(currentPos);
            Instantiate(roomPrefab, currentPos, Quaternion.identity, transform);
        }
    }

    Vector2 GetRandomNeighbor(Vector2 pos)
    {
        int dir = Random.Range(0, 4);
        switch (dir)
        {
            case 0: return pos + Vector2.up * roomOffset;
            case 1: return pos + Vector2.right * roomOffset;
            case 2: return pos + Vector2.down * roomOffset;
            case 3: return pos + Vector2.left * roomOffset;
            default: return pos;
        }
    }
}
