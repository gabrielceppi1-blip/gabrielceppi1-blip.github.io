using UnityEngine;

namespace CombatZone
{
    [CreateAssetMenu(menuName = "Combat Zone/Weapon")]
    public class WeaponData : ScriptableObject
    {
        public WeaponStats Stats = new WeaponStats();
    }
}
