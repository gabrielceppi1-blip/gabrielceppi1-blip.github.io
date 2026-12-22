using System;
using UnityEngine;

namespace CombatZone
{
    /// <summary>Weapon tuning. Angles in degrees, distances in metres, times in seconds.</summary>
    [Serializable]
    public class WeaponStats
    {
        public string DisplayName = "Braise 71";
        public bool Automatic = true;
        public float RoundsPerMinute = 600f;
        public int MagazineSize = 30;
        public float ReloadTime = 1.9f;

        public float Damage = 24f;
        public float MinDamage = 14f;
        public float FalloffStart = 25f;
        public float FalloffEnd = 60f;
        public float MaxRange = 200f;

        public float HipSpread = 1.6f;
        public float AimSpread = 0.1f;
        public float MovingSpread = 1.2f;
        public float AimTime = 0.18f;
        public float AimFieldOfView = 55f;

        // Kick of each shot: x = sideways, y = up. The last entry repeats.
        // Always the same pattern, so that players can learn it.
        public Vector2[] Recoil =
        {
            new Vector2(0f, 0.55f), new Vector2(0.05f, 0.6f), new Vector2(0.1f, 0.6f), new Vector2(0.15f, 0.55f),
            new Vector2(0.25f, 0.45f), new Vector2(0.3f, 0.4f), new Vector2(0.3f, 0.3f), new Vector2(0.2f, 0.3f),
            new Vector2(-0.1f, 0.3f), new Vector2(-0.3f, 0.25f), new Vector2(-0.4f, 0.25f), new Vector2(-0.4f, 0.2f),
            new Vector2(-0.3f, 0.2f), new Vector2(-0.1f, 0.2f), new Vector2(0.15f, 0.2f), new Vector2(0.2f, 0.2f)
        };

        public float RecoilRecoveryDelay = 0.12f;
        public float RecoilRecoverySpeed = 14f;

        public float ShotInterval
        {
            get { return 60f / RoundsPerMinute; }
        }

        /// <summary>Rarity makes a weapon more comfortable, never more powerful per bullet.</summary>
        public WeaponStats ForRarity(int rarity)
        {
            WeaponStats copy = (WeaponStats)MemberwiseClone();
            copy.MagazineSize += 6 * rarity;
            copy.ReloadTime *= 1f - 0.12f * rarity;
            copy.HipSpread *= 1f - 0.15f * rarity;
            return copy;
        }

        public float DamageAt(float distance)
        {
            return Mathf.Lerp(Damage, MinDamage, Mathf.InverseLerp(FalloffStart, FalloffEnd, distance));
        }
    }
}
