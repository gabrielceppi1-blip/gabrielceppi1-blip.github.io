using System.Collections.Generic;
using NUnit.Framework;
using UnityEngine;

namespace CombatZone.Tests
{
    public class SignalTests
    {
        private const float Dt = 1f / 60f;

        private readonly MovementSettings movement = new MovementSettings();
        private readonly WeaponStats stats = new WeaponStats();

        private static BoxWorld World(SignalMap map)
        {
            BoxWorld world = new BoxWorld();
            foreach (GreyboxBox box in map.Boxes)
            {
                world.Add(box.Center, box.Size);
            }

            return world;
        }

        [Test]
        public void EveryStreetIsFree()
        {
            SignalMap map = new SignalMap(1);
            BoxWorld world = World(map);
            for (int i = 0; i < map.Count; i++)
            {
                Vector3 a = map.Node(i) + Vector3.up * 0.1f;
                Assert.AreEqual(i, map.Nearest(a));
                Assert.IsFalse(world.Overlaps(a, 1.8f));
                foreach (Vector3 step in new[] { new Vector3(50f, 0f, 0f), new Vector3(0f, 0f, 50f) })
                {
                    Vector3 b = a + step;
                    Assert.IsTrue(b.x > 750f || b.z > 750f || !world.Blocked(a, b), "Street " + a.x + "," + a.z);
                }
            }
        }

        [Test]
        public void StormShrinksMovesAndIsAnnounced()
        {
            for (int seed = 0; seed < 200; seed++)
            {
                StormSettings settings = new StormSettings();
                Storm storm = new Storm(settings, seed);
                Assert.That(storm.EndTime, Is.InRange(12f * 60f, 13.5f * 60f));
                StormCircle before = storm.At(0f, out StormCircle announced, out float wait, out _);
                Assert.AreEqual(60f, wait);
                float moved = 0f;
                for (float t = 1f; t <= storm.EndTime; t += 1f)
                {
                    StormCircle now = storm.At(t, out StormCircle next, out _, out _);
                    Assert.LessOrEqual(now.Radius, before.Radius + 0.01f);
                    float drift = (now.Center - before.Center).magnitude + before.Radius - now.Radius;
                    Assert.Less(drift, 10.5f, "The storm must stay possible to outrun");
                    moved += (now.Center - before.Center).magnitude;
                    before = now;
                }

                Assert.Greater(moved, 100f);
                Assert.Less(Mathf.Abs(storm.FinalPoint.x), 751f);
                Assert.AreEqual(5, SettingsCount(settings));
            }
        }

        private static int SettingsCount(StormSettings s)
        {
            return s.Radii.Length == s.ShrinkTimes.Length && s.DamagePerSecond.Length == s.Radii.Length + 1 ? s.Radii.Length : -1;
        }

        private static SignalMatch NewMatch(params int[] teams)
        {
            return new SignalMatch(new SignalSettings(), new SignalMap(1), teams, 5);
        }

        private static void Run(SignalMatch match, float seconds)
        {
            for (float t = 0f; t < seconds && !match.Over; t += 0.1f)
            {
                match.Step(0.1f);
            }
        }

        [Test]
        public void TeamsLandFarFromEachOther()
        {
            SignalMap map = new SignalMap(1);
            for (int seed = 0; seed < 200; seed++)
            {
                Vector3 mine = map.Node(seed * 4 % map.Count);
                Vector3[] drops = { mine, mine, mine };
                SignalMatch.SpreadDrops(drops, map, seed);
                Assert.AreEqual(0f, (drops[0] - mine).magnitude, "The player's choice is kept");
                Assert.Greater((drops[0] - drops[1]).magnitude, 300f);
                Assert.Greater((drops[0] - drops[2]).magnitude, 300f);
                Assert.Greater((drops[1] - drops[2]).magnitude, 300f);
            }
        }

        [Test]
        public void AntennaBringsATeamMateBackOnlyOnce()
        {
            SignalMatch match = NewMatch(0, 0, 1);
            Antenna antenna = match.Antennas[0];
            SignalPlayer user = match.Players[0];
            SignalPlayer friend = match.Players[1];
            user.Position = antenna.Position;
            user.Buttons = PlayerButtons.Use;
            match.Eliminate(friend);
            Run(match, 5f);
            Assert.IsFalse(friend.Alive);
            List<string> news = new List<string>();
            Assert.IsTrue(match.TakeNews(news), "Everyone is told");
            Run(match, 1.5f);
            Assert.IsTrue(friend.Alive);
            match.Eliminate(friend);
            Run(match, 20f);
            Assert.IsFalse(friend.Alive);
        }

        [Test]
        public void HoldingTheFinalAntennaWins()
        {
            SignalMatch match = NewMatch(0, 1);
            match.Players[0].Position = match.Storm.FinalPoint;
            match.Players[1].Position = match.Storm.FinalPoint + new Vector3(3f, 0f, 0f);
            Run(match, match.Storm.EndTime + 60f);
            Assert.IsFalse(match.Over, "Contested: nobody wins");
            match.Players[1].Position = match.Storm.FinalPoint + new Vector3(30f, 0f, 0f);
            Run(match, 44f);
            Assert.IsFalse(match.Over);
            Run(match, 2f);
            Assert.AreEqual(0, match.Winner);
        }

        [Test]
        public void LootImprovesThePlayer()
        {
            SignalMatch match = NewMatch(0, 1);
            SignalPlayer p = match.Players[0];
            foreach (LootItem item in match.Loot)
            {
                p.Position = item.Position;
                match.Step(0.01f);
                p.Armor += p.GainedArmor;
                Assert.LessOrEqual(p.Armor, 75f);
            }

            Assert.AreEqual(Rarity.Signal, p.Weapon);
            Assert.AreEqual(75f, p.Armor);
            Assert.AreEqual(3, p.Heals);
            Assert.AreEqual(2, p.Gadgets);
            p.Health = 20f;
            p.Buttons = PlayerButtons.Heal | PlayerButtons.Gadget;
            match.Step(0.01f);
            Assert.IsTrue(p.GadgetFired);
            float healed = 0f;
            for (int i = 0; i < 260; i++) { match.Step(0.01f); healed += p.GainedHealth; }
            Assert.AreEqual(60f, healed);
        }

        [TestCase(1)]
        [TestCase(2)]
        [TestCase(3)]
        public void FullMatchWithElevenBotsEnds(int seed)
        {
            SignalMap map = new SignalMap(seed);
            int[] teams = { 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2 };
            SignalMatch match = new SignalMatch(new SignalSettings(), map, teams, seed);
            BoxWorld[] worlds = new BoxWorld[teams.Length];
            BotBrain[] brains = new BotBrain[teams.Length];
            MotorState[] motors = new MotorState[teams.Length];
            WeaponState[] weapons = new WeaponState[teams.Length];
            int[] targets = new int[teams.Length];
            int fights = 0, stormDeaths = 0, returns = 0, taken = 0;

            for (int i = 0; i < teams.Length; i++)
            {
                worlds[i] = World(map);
                brains[i] = new BotBrain(new BotSettings(), map, seed * 50 + i);
                Vector3 drop = map.Node(map.Nearest(SignalMap.Districts[(teams[i] + seed) % 6].Center));
                Land(i, drop + new Vector3(i % 4 * 1.5f, 100f, 0f));
            }

            void Land(int i, Vector3 position)
            {
                motors[i] = MotorState.Create(position, movement);
                weapons[i] = WeaponState.Create(stats);
                worlds[i].Teleport(position);
                brains[i].Reset(0f);
                targets[i] = -1;
            }

            int tick = 0;
            for (; !match.Over && tick < 16 * 60 * 60; tick++)
            {
                for (int i = 0; i < teams.Length; i++)
                {
                    SignalPlayer p = match.Players[i];
                    if (!p.Alive)
                    {
                        continue;
                    }

                    if ((tick + i) % 6 == 0)
                    {
                        targets[i] = Look(i);
                    }

                    if ((tick + i) % 60 == 0)
                    {
                        brains[i].SetObjective(match.ObjectiveFor(i));
                    }

                    int target = targets[i] >= 0 && match.Players[targets[i]].Alive ? targets[i] : -1;
                    BotSenses senses = new BotSenses { Motor = motors[i], Weapon = weapons[i], TargetVisible = target >= 0 };
                    if (target >= 0) { senses.TargetPoint = Chest(target); }
                    PlayerCommand cmd = brains[i].Think(senses, tick, Dt);
                    p.Buttons = cmd.Buttons = cmd.Buttons | match.ButtonsFor(i, brains[i].InFight);
                    PlayerMotor.Step(ref motors[i], cmd, movement, worlds[i], Dt);
                    p.Position = motors[i].Position;
                    if (WeaponLogic.Step(ref weapons[i], cmd, stats, Dt))
                    {
                        WeaponLogic.AddRecoil(ref weapons[i], stats);
                        if (target >= 0) { Fire(i, target, cmd); }
                    }
                }

                match.Step(Dt);
                for (int i = 0; i < teams.Length; i++)
                {
                    SignalPlayer p = match.Players[i];
                    if (p.ComesBack) { Land(i, p.ComeBackPoint); returns++; }
                    p.Armor += p.GainedArmor;
                    p.Health = Mathf.Min(100f, p.Health + p.GainedHealth) - p.StormDamage;
                    if (p.Alive && p.Health <= 0f) { match.Eliminate(p); stormDeaths++; }
                }
            }

            Vector3 Eye(int i) { return motors[i].Position + Vector3.up * motors[i].EyeHeight; }
            Vector3 Chest(int i) { return motors[i].Position + Vector3.up * 1.15f; }

            int Look(int i)
            {
                int best = -1;
                float bestDistance = 55f;
                for (int j = 0; j < teams.Length; j++)
                {
                    float d = (Chest(j) - Eye(i)).magnitude;
                    if (teams[j] != teams[i] && match.Players[j].Alive && d < bestDistance
                        && brains[i].CanSee(Eye(i), Chest(j)) && !worlds[i].Blocked(Eye(i), Chest(j)))
                    {
                        best = j;
                        bestDistance = d;
                    }
                }

                return best;
            }

            void Fire(int i, int j, PlayerCommand cmd)
            {
                Vector2 offset = WeaponLogic.SpreadOffset(cmd.Tick, 1f);
                Vector3 direction = PlayerMotor.Direction(cmd.Yaw + offset.x, cmd.Pitch + offset.y);
                Vector3 to = motors[j].Position + Vector3.up * 0.9f - Eye(i);
                float along = Vector3.Dot(to, direction);
                Vector3 miss = direction * along - to;
                if (along < 0f || Mathf.Abs(miss.y) > 0.9f || miss.x * miss.x + miss.z * miss.z > 0.09f || worlds[i].Blocked(Eye(i), Chest(j)))
                {
                    return;
                }

                SignalPlayer v = match.Players[j];
                float damage = stats.DamageAt(along);
                float absorbed = Mathf.Min(v.Armor, damage);
                v.Armor -= absorbed;
                v.Health -= damage - absorbed;
                brains[j].OnDamaged(motors[i].Position);
                if (v.Health <= 0f) { match.Eliminate(v); fights++; }
            }

            foreach (LootItem item in match.Loot) { taken += item.Taken ? 1 : 0; }
            TestContext.WriteLine("Seed " + seed + ": " + (tick / 3600f).ToString("0.0") + " min, winner team " + (match.Winner + 1)
                + ", eliminations " + fights + ", storm " + stormDeaths + ", returns " + returns + ", loot " + taken + "/" + match.Loot.Count);
            Assert.IsTrue(match.Over, "The match must end");
            Assert.AreNotEqual(SignalMatch.NoTeam, match.Winner);
            Assert.Greater(taken, 15);
            Assert.LessOrEqual(stormDeaths, 3, "Bots must flee the storm");
        }
    }
}
