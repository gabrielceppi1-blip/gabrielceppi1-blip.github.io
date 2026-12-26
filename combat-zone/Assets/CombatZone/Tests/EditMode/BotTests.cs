using System.Collections.Generic;
using NUnit.Framework;
using UnityEngine;

namespace CombatZone.Tests
{
    public class BotTests
    {
        private const float Dt = 1f / 60f;

        private class Fighter
        {
            public BoxWorld World;
            public BotBrain Brain;
            public MotorState Motor;
            public WeaponState Weapon;
            public int Team;
            public float Health = 100f;
            public float Respawn;
            public int Eliminations;
            public Fighter Target;
        }

        private readonly MovementSettings movement = new MovementSettings();
        private readonly WeaponStats stats = new WeaponStats();

        private static NavGraph Graph()
        {
            return new NavGraph(GreyboxLayout.Nodes, GreyboxLayout.Links);
        }

        // The box world has no slopes, so links on the ramp (nodes 31 and 32) are only checked in Unity.
        private static bool UsesRamp(NavLink link)
        {
            return link.From >= 31 || link.To >= 31;
        }

        private Fighter Create(BotSettings settings, NavGraph graph, int seed, Vector3 position, float yaw)
        {
            Fighter f = new Fighter { World = BoxWorld.FromLayout(true), Brain = new BotBrain(settings, graph, seed) };
            Place(f, position, yaw);
            return f;
        }

        private void Place(Fighter f, Vector3 position, float yaw)
        {
            f.World.Teleport(position);
            f.Motor = MotorState.Create(position, movement);
            f.Weapon = WeaponState.Create(stats);
            f.Health = 100f;
            f.Brain.Reset(yaw);
        }

        private bool Tick(Fighter f, int tick, out PlayerCommand cmd)
        {
            BotSenses senses = new BotSenses { Motor = f.Motor, Weapon = f.Weapon };
            if (f.Target != null)
            {
                senses.TargetVisible = true;
                senses.TargetPoint = Chest(f.Target);
            }

            cmd = f.Brain.Think(senses, tick, Dt);
            PlayerMotor.Step(ref f.Motor, cmd, movement, f.World, Dt);
            return WeaponLogic.Step(ref f.Weapon, cmd, stats, Dt);
        }

        private static Vector3 Eye(Fighter f)
        {
            return f.Motor.Position + Vector3.up * f.Motor.EyeHeight;
        }

        private static Vector3 Chest(Fighter f)
        {
            return f.Motor.Position + Vector3.up * (f.Motor.Height * 0.65f);
        }

        [Test]
        public void EveryNodeCanReachEveryOther()
        {
            NavGraph graph = Graph();
            List<int> path = new List<int>();
            for (int a = 0; a < graph.Count; a++)
            {
                for (int b = 0; b < graph.Count; b++)
                {
                    Assert.IsTrue(graph.FindPath(a, b, path), a + " to " + b);
                }
            }
        }

        [Test]
        public void BotsCanTravelEveryLink()
        {
            foreach (NavLink link in GreyboxLayout.Links)
            {
                if (UsesRamp(link))
                {
                    continue;
                }

                CheckLink(link.From, link.To);
                if (link.BothWays)
                {
                    CheckLink(link.To, link.From);
                }
            }
        }

        private void CheckLink(int from, int to)
        {
            NavGraph graph = Graph();
            Fighter f = Create(new BotSettings(), graph, 1, graph.Node(from) + Vector3.up * 0.05f, 0f);
            f.Brain.SetPathTo(from, to);
            Vector3 goal = graph.Node(to);
            bool arrived = false;
            for (int i = 0; i < 480 && !arrived; i++)
            {
                Tick(f, i, out _);
                Vector3 d = goal - f.Motor.Position;
                arrived = Mathf.Abs(d.y) < 1f && d.x * d.x + d.z * d.z < 1f;
            }

            Vector3 p = f.Motor.Position;
            Assert.IsTrue(arrived, "Link " + from + " to " + to + " ended at " + p.x + ", " + p.y + ", " + p.z);
        }

        [Test]
        public void BotHitsAVisibleTargetAfterItsReactionTime()
        {
            BotSettings settings = new BotSettings();
            Fighter shooter = Create(settings, Graph(), 3, new Vector3(-17f, 0.05f, 6f), 0f);
            shooter.Target = Create(settings, Graph(), 4, new Vector3(-17f, 0.05f, 21f), 0f);
            int firstShot = -1;
            int hits = 0;
            for (int i = 0; i < 180; i++)
            {
                if (Tick(shooter, i, out PlayerCommand cmd))
                {
                    firstShot = firstShot < 0 ? i : firstShot;
                    hits += Shoot(shooter, shooter.Target, cmd, out _) ? 1 : 0;
                }
            }

            Assert.GreaterOrEqual(firstShot * Dt, settings.ReactionTime - 2f * Dt);
            Assert.Greater(hits, 2);
        }

        [Test]
        public void SimulatedMatchesProduceFairFights()
        {
            int south = 0;
            int north = 0;
            for (int seed = 0; seed < 8; seed++)
            {
                Simulate(new BotSettings(), new BotSettings(), seed, ref south, ref north);
            }

            TestContext.WriteLine("8 rounds of 3 minutes, normal bots: south " + south + ", north " + north);
            Assert.Greater(south + north, 80, "Bots should find and eliminate each other");
            Assert.Less(Mathf.Abs(south - north), (south + north) * 0.25f, "The map should not favour one side");
        }

        [Test]
        public void HarderBotsWin()
        {
            int easy = 0;
            int hard = 0;
            for (int seed = 0; seed < 4; seed++)
            {
                Simulate(BotSettings.Easy(), BotSettings.Hard(), seed, ref easy, ref hard);
            }

            TestContext.WriteLine("4 rounds: easy " + easy + ", hard " + hard);
            Assert.Greater(hard, easy * 2);
        }

        private void Simulate(BotSettings a, BotSettings b, int seed, ref int scoreA, ref int scoreB)
        {
            List<Fighter> all = new List<Fighter>();
            for (int i = 0; i < 6; i++)
            {
                int team = i % 2;
                Fighter f = Create(team == 0 ? a : b, Graph(), seed * 100 + i, GreyboxLayout.TeamSpawns(team)[i / 2], team * 180f);
                f.Team = team;
                all.Add(f);
            }

            for (int tick = 0; tick < 180 * 60; tick++)
            {
                // Alternate the order, so that acting first gives no side an advantage.
                for (int n = 0; n < all.Count; n++)
                {
                    int index = tick % 2 == 0 ? n : all.Count - 1 - n;
                    Fighter f = all[index];
                    if (f.Health <= 0f)
                    {
                        f.Respawn -= Dt;
                        if (f.Respawn <= 0f)
                        {
                            Place(f, GreyboxLayout.TeamSpawns(f.Team)[(tick + n) % 5], f.Team * 180f);
                        }

                        continue;
                    }

                    if ((tick + index) % 6 == 0 || (f.Target != null && f.Target.Health <= 0f))
                    {
                        f.Target = Look(f, all);
                    }

                    if (Tick(f, tick, out PlayerCommand cmd))
                    {
                        FireAt(f, all, cmd);
                    }

                    Assert.Greater(f.Motor.Position.y, -1f, "A bot left the map");
                }
            }

            foreach (Fighter f in all)
            {
                if (f.Team == 0) { scoreA += f.Eliminations; } else { scoreB += f.Eliminations; }
            }
        }

        private static Fighter Look(Fighter f, List<Fighter> all)
        {
            Fighter best = null;
            float bestDistance = float.MaxValue;
            foreach (Fighter other in all)
            {
                float distance = (Chest(other) - Eye(f)).magnitude;
                if (other.Team != f.Team && other.Health > 0f && distance < bestDistance
                    && f.Brain.CanSee(Eye(f), Chest(other)) && !f.World.Blocked(Eye(f), Chest(other)))
                {
                    best = other;
                    bestDistance = distance;
                }
            }

            return best;
        }

        private void FireAt(Fighter f, List<Fighter> all, in PlayerCommand cmd)
        {
            foreach (Fighter other in all)
            {
                if (other.Team == f.Team || other.Health <= 0f || !Shoot(f, other, cmd, out float distance))
                {
                    continue;
                }

                other.Health -= stats.DamageAt(distance);
                other.Brain.OnDamaged(f.Motor.Position);
                if (other.Health <= 0f)
                {
                    other.Respawn = 3f;
                    f.Eliminations++;
                }

                break;
            }
        }

        // The recoil is added after the direction is computed, as in PlayerWeapon.
        private bool Shoot(Fighter f, Fighter other, in PlayerCommand cmd, out float distance)
        {
            float spread = WeaponLogic.Spread(f.Weapon, stats, f.Motor.HorizontalSpeed, f.Motor.Mode == MotorMode.Ground);
            Vector2 offset = WeaponLogic.SpreadOffset(cmd.Tick, spread);
            Vector3 direction = PlayerMotor.Direction(cmd.Yaw + offset.x, cmd.Pitch + offset.y);
            WeaponLogic.AddRecoil(ref f.Weapon, stats);

            Vector3 eye = Eye(f);
            Vector3 middle = other.Motor.Position + Vector3.up * (other.Motor.Height * 0.5f);
            distance = Vector3.Dot(middle - eye, direction);
            Vector3 miss = eye + direction * distance - middle;
            bool onBody = distance > 0f && Mathf.Abs(miss.y) < other.Motor.Height * 0.5f
                && miss.x * miss.x + miss.z * miss.z < 0.09f;
            return onBody && !f.World.Blocked(eye, eye + direction * distance);
        }
    }
}
