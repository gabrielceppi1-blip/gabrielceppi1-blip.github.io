using UnityEngine;

namespace CombatZone
{
    public struct DamageInfo
    {
        public float Amount;
        public Vector3 Point;
        public Vector3 Direction;
        public bool Critical;
    }

    public interface IDamageable
    {
        /// <returns>True when this hit knocks the target out.</returns>
        bool TakeDamage(in DamageInfo info);
    }
}
