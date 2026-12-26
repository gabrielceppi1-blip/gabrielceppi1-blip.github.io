using NUnit.Framework;
using UnityEngine;

namespace CombatZone.Tests
{
    public class WeaponLogicTests
    {
        private const float Dt = 1f / 60f;

        private static int Fire(ref WeaponState state, WeaponStats stats, int ticks, PlayerButtons buttons)
        {
            int shots = 0;
            PlayerCommand cmd = new PlayerCommand { Buttons = buttons };
            for (int i = 0; i < ticks; i++)
            {
                if (WeaponLogic.Step(ref state, cmd, stats, Dt))
                {
                    WeaponLogic.AddRecoil(ref state, stats);
                    shots++;
                }
            }

            return shots;
        }

        [TestCase(600f)]
        [TestCase(750f)]
        [TestCase(420f)]
        public void FireRateIsExact(float rpm)
        {
            WeaponStats stats = new WeaponStats { RoundsPerMinute = rpm, MagazineSize = 1000 };
            WeaponState state = WeaponState.Create(stats);
            Assert.AreEqual(rpm / 6f, Fire(ref state, stats, 600, PlayerButtons.Fire), 1.01f);
        }

        [Test]
        public void EmptyMagazineStopsThenReloads()
        {
            WeaponStats stats = new WeaponStats();
            WeaponState state = WeaponState.Create(stats);
            Assert.AreEqual(30, Fire(ref state, stats, 600, PlayerButtons.Fire));
            Fire(ref state, stats, 1, PlayerButtons.Reload);
            Assert.IsTrue(state.Reloading);
            Fire(ref state, stats, 120, PlayerButtons.None);
            Assert.AreEqual(30, state.Ammo);
        }

        [Test]
        public void SemiAutomaticFiresOncePerPress()
        {
            WeaponStats stats = new WeaponStats { Automatic = false };
            WeaponState state = WeaponState.Create(stats);
            Assert.AreEqual(1, Fire(ref state, stats, 60, PlayerButtons.Fire));
        }

        [Test]
        public void RecoilIsRepeatableAndRecovers()
        {
            WeaponStats stats = new WeaponStats();
            WeaponState a = WeaponState.Create(stats);
            WeaponState b = WeaponState.Create(stats);
            Fire(ref a, stats, 60, PlayerButtons.Fire);
            Fire(ref b, stats, 60, PlayerButtons.Fire);
            Assert.AreEqual(a.Recoil.x, b.Recoil.x);
            Assert.AreEqual(a.Recoil.y, b.Recoil.y);
            Assert.Greater(a.Recoil.y, 2f);
            Fire(ref a, stats, 90, PlayerButtons.None);
            Assert.AreEqual(0f, a.Recoil.magnitude);
        }

        [Test]
        public void DamageFallsWithDistance()
        {
            WeaponStats stats = new WeaponStats();
            Assert.AreEqual(24f, stats.DamageAt(10f), 0.001f);
            Assert.AreEqual(14f, stats.DamageAt(150f), 0.001f);
            Assert.Less(stats.DamageAt(45f), 24f);
        }

        [Test]
        public void SpreadStaysInsideTheCrosshair()
        {
            for (int tick = 0; tick < 5000; tick++)
            {
                Assert.LessOrEqual(WeaponLogic.SpreadOffset(tick, 1.5f).magnitude, 1.5001f);
            }
        }
    }
}
