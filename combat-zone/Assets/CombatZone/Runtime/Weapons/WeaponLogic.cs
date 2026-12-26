using UnityEngine;

namespace CombatZone
{
    public struct WeaponState
    {
        public int Ammo;
        public float Cooldown;
        public float ReloadLeft;
        public float AimBlend;
        public int BurstIndex;
        public float SinceShot;
        public bool TriggerWasHeld;
        public Vector2 Recoil;

        public bool Reloading
        {
            get { return ReloadLeft > 0f; }
        }

        public static WeaponState Create(WeaponStats stats)
        {
            return new WeaponState { Ammo = stats.MagazineSize, SinceShot = 10f };
        }
    }

    /// <summary>Weapon rules for one fixed tick, without any scene access.</summary>
    public static class WeaponLogic
    {
        /// <returns>True when a round leaves the barrel during this tick.</returns>
        public static bool Step(ref WeaponState s, in PlayerCommand cmd, WeaponStats stats, float dt)
        {
            bool trigger = cmd.Has(PlayerButtons.Fire);
            bool newPress = trigger && !s.TriggerWasHeld;
            s.TriggerWasHeld = trigger;
            s.SinceShot += dt;

            // Keep at most one tick of lateness, so the average fire rate stays exact.
            s.Cooldown = Mathf.Max(s.Cooldown - dt, -dt);

            if (s.Reloading)
            {
                s.ReloadLeft -= dt;
                if (s.ReloadLeft <= 0f)
                {
                    s.ReloadLeft = 0f;
                    s.Ammo = stats.MagazineSize;
                }
            }

            bool aiming = cmd.Has(PlayerButtons.Aim) && !s.Reloading;
            s.AimBlend = Mathf.MoveTowards(s.AimBlend, aiming ? 1f : 0f, dt / stats.AimTime);

            if (s.SinceShot > stats.RecoilRecoveryDelay)
            {
                s.BurstIndex = 0;
                s.Recoil = Vector2.MoveTowards(s.Recoil, Vector2.zero, stats.RecoilRecoverySpeed * dt);
            }

            bool wantsReload = cmd.Has(PlayerButtons.Reload) && s.Ammo < stats.MagazineSize;
            if (!s.Reloading && (wantsReload || (s.Ammo == 0 && newPress)))
            {
                s.ReloadLeft = stats.ReloadTime;
            }

            bool wantsShot = stats.Automatic ? trigger : newPress;
            if (!wantsShot || s.Reloading || s.Ammo <= 0 || s.Cooldown > 0.0001f)
            {
                return false;
            }

            s.Ammo--;
            s.Cooldown += stats.ShotInterval;
            s.SinceShot = 0f;
            return true;
        }

        /// <summary>Applied after the shot direction is computed: the first round goes where you aim.</summary>
        public static void AddRecoil(ref WeaponState s, WeaponStats stats)
        {
            if (stats.Recoil.Length > 0)
            {
                s.Recoil += stats.Recoil[Mathf.Min(s.BurstIndex, stats.Recoil.Length - 1)];
            }

            s.BurstIndex++;
        }

        public static float Spread(in WeaponState s, WeaponStats stats, float speed, bool grounded)
        {
            float moving = grounded ? Mathf.Clamp01(speed / 7f) : 1f;
            float hip = stats.HipSpread + stats.MovingSpread * moving;
            return Mathf.Lerp(hip, stats.AimSpread, s.AimBlend);
        }

        /// <summary>Same tick, same spread: the server will be able to recompute each shot.</summary>
        public static Vector2 SpreadOffset(int tick, float spread)
        {
            uint a = Hash((uint)tick);
            uint b = Hash(a);
            float angle = (a & 0xFFFF) / 65535f * Mathf.PI * 2f;
            float radius = Mathf.Sqrt((b & 0xFFFF) / 65535f) * spread;
            return new Vector2(Mathf.Cos(angle), Mathf.Sin(angle)) * radius;
        }

        private static uint Hash(uint x)
        {
            unchecked
            {
                x = (x ^ 61u) ^ (x >> 16);
                x *= 9u;
                x ^= x >> 4;
                x *= 0x27d4eb2du;
                return x ^ (x >> 15);
            }
        }
    }
}
