using UnityEngine;

[CreateAssetMenu(fileName = "NewPowerup", menuName = "NeonDungeon/Powerup")]
public class PowerupData : ScriptableObject
{
    public string powerupName;
    public float speedBoost;
    public float healthBoost;
    public Sprite icon;
}
