using UnityEngine;

namespace CombatZone
{
    public class Firearm
    {
        public string Name;
        public WeaponStats Stats;
        public int Pellets = 1;
        public int Reserve;
        public float HeadBonus = 1.5f;
    }

    /// <summary>The weapons of the battle royale. The number is also the loot number.</summary>
    public static class Arsenal
    {
        public const int Pistol = 0;
        public const int Rifle = 1;
        public const int Heavy = 2;
        public const int Smg = 3;
        public const int Shotgun = 4;
        public const int Sniper = 5;

        public static readonly Firearm[] All =
        {
            Make("Brume 9", false, 380f, 15, 1.4f, 24f, 15f, 18f, 45f, 1.3f, 0.15f, 62f, 45, 0.5f),
            Make("Braise 71", true, 720f, 30, 2f, 25f, 18f, 40f, 90f, 1.7f, 0.08f, 52f, 120, 0.75f),
            Make("Titan 762", true, 580f, 30, 2.4f, 33f, 24f, 45f, 100f, 2f, 0.1f, 52f, 90, 1.15f),
            Make("Frelon 9", true, 900f, 32, 1.7f, 20f, 11f, 16f, 45f, 1.2f, 0.2f, 60f, 128, 0.55f),
            Make("Bélier 12", false, 75f, 7, 2.8f, 15f, 3f, 9f, 24f, 3.2f, 2.4f, 62f, 28, 3f),
            Make("Faucon 338", false, 45f, 5, 3f, 115f, 95f, 120f, 300f, 4.5f, 0.02f, 16f, 20, 3.5f)
        };

        static Arsenal()
        {
            All[Shotgun].Pellets = 8;
            All[Sniper].HeadBonus = 2.5f;
            All[Sniper].Stats.AimTime = 0.3f;
            All[Smg].Stats.AimTime = 0.13f;
        }

        private static Firearm Make(string name, bool auto, float rate, int magazine, float reload, float damage, float minDamage,
            float near, float far, float hip, float aimed, float view, int reserve, float kick)
        {
            WeaponStats s = new WeaponStats
            {
                DisplayName = name, Automatic = auto, RoundsPerMinute = rate, MagazineSize = magazine, ReloadTime = reload,
                Damage = damage, MinDamage = minDamage, FalloffStart = near, FalloffEnd = far, MaxRange = 350f,
                HipSpread = hip, AimSpread = aimed, AimFieldOfView = view
            };
            for (int i = 0; i < s.Recoil.Length; i++)
            {
                s.Recoil[i] = s.Recoil[i] * kick;
            }

            return new Firearm { Name = name, Stats = s, Reserve = reserve };
        }
    }
}
