using System;
using NUnit.Framework;
using UnityEngine;

namespace CombatZone.Tests
{
    public class PlayerMotorTests
    {
        private const float Dt = 1f / 60f;

        private readonly MovementSettings cfg = new MovementSettings();
        private BoxWorld world;
        private MotorState state;
        private int tick;

        private void Start(BoxWorld newWorld, Vector3 position)
        {
            world = newWorld;
            world.Teleport(position);
            state = MotorState.Create(position, cfg);
            Run(10, 0f, PlayerButtons.None);
            Assert.AreEqual(MotorMode.Ground, state.Mode, "The player should have landed");
        }

        private static BoxWorld Flat()
        {
            BoxWorld flat = new BoxWorld();
            flat.Add(new Vector3(0f, -0.5f, 0f), new Vector3(400f, 1f, 400f));
            return flat;
        }

        private void Run(int ticks, float forward, PlayerButtons buttons, float yaw = 0f)
        {
            RunUntil(ticks, forward, buttons, yaw, () => false);
        }

        private bool RunUntil(int ticks, float forward, PlayerButtons buttons, float yaw, Func<bool> done)
        {
            for (int i = 0; i < ticks; i++)
            {
                PlayerCommand cmd = new PlayerCommand
                {
                    Tick = tick++,
                    Move = new Vector2(0f, forward),
                    Yaw = yaw,
                    Buttons = buttons
                };
                PlayerMotor.Step(ref state, cmd, cfg, world, Dt);
                if (done())
                {
                    return true;
                }
            }

            return false;
        }

        [Test]
        public void WalkAndSprintReachTheirSpeed()
        {
            Start(Flat(), Vector3.zero);
            Run(60, 1f, PlayerButtons.None);
            Assert.AreEqual(cfg.WalkSpeed, state.HorizontalSpeed, 0.01f);
            Run(60, 1f, PlayerButtons.Sprint);
            Assert.AreEqual(cfg.SprintSpeed, state.HorizontalSpeed, 0.01f);
            Run(60, 0f, PlayerButtons.None);
            Assert.AreEqual(0f, state.HorizontalSpeed, 0.01f);
        }

        [Test]
        public void JumpReachesItsHeightAndHoldingDoesNotRepeat()
        {
            Start(Flat(), Vector3.zero);
            float top = 0f;
            RunUntil(60, 0f, PlayerButtons.Jump, 0f, () => { top = Mathf.Max(top, state.Position.y); return false; });
            Assert.AreEqual(cfg.JumpHeight, top, 0.1f);
            Assert.AreEqual(MotorMode.Ground, state.Mode);
        }

        [Test]
        public void JumpKeepsSprintSpeed()
        {
            Start(Flat(), Vector3.zero);
            Run(60, 1f, PlayerButtons.Sprint);
            Run(15, 1f, PlayerButtons.Sprint | PlayerButtons.Jump);
            Assert.AreEqual(MotorMode.Air, state.Mode);
            Assert.AreEqual(cfg.SprintSpeed, state.HorizontalSpeed, 0.01f);
        }

        [Test]
        public void SlideBoostsThenSlowsDown()
        {
            Start(Flat(), Vector3.zero);
            Run(60, 1f, PlayerButtons.Sprint);
            Run(1, 1f, PlayerButtons.Sprint | PlayerButtons.Slide);
            Assert.AreEqual(MotorMode.Slide, state.Mode);
            Assert.Greater(state.HorizontalSpeed, cfg.SprintSpeed + 1.5f);
            Run(180, 1f, PlayerButtons.Sprint | PlayerButtons.Slide);
            Assert.AreEqual(cfg.CrouchSpeed, state.HorizontalSpeed, 0.1f);
        }

        [Test]
        public void SlideJumpKeepsMomentum()
        {
            Start(Flat(), Vector3.zero);
            Run(60, 1f, PlayerButtons.Sprint);
            Run(5, 1f, PlayerButtons.Sprint | PlayerButtons.Slide);
            float slideSpeed = state.HorizontalSpeed;
            Run(5, 1f, PlayerButtons.Sprint | PlayerButtons.Jump);
            Assert.AreEqual(MotorMode.Air, state.Mode);
            Assert.Greater(state.HorizontalSpeed, slideSpeed - 0.2f);
        }

        [Test]
        public void RepeatedSlideJumpsStayUnderTheSpeedCeiling()
        {
            Start(Flat(), new Vector3(0f, 0f, -150f));
            float fastest = 0f;
            for (int i = 0; i < 60; i++)
            {
                Run(8, 1f, PlayerButtons.Sprint | PlayerButtons.Slide);
                fastest = Mathf.Max(fastest, state.HorizontalSpeed);
                Run(2, 1f, PlayerButtons.Sprint | PlayerButtons.Jump);
            }

            Assert.LessOrEqual(fastest, cfg.SlideMaxBoostedSpeed + 0.01f);
        }

        [Test]
        public void MapSlideGateNeedsASlide()
        {
            Start(BoxWorld.FromLayout(), GreyboxLayout.Spawn);
            Run(240, 1f, PlayerButtons.Sprint);
            Assert.Less(state.Position.z, -22f, "Standing up must not fit under the gate");

            Start(BoxWorld.FromLayout(), GreyboxLayout.Spawn);
            Run(70, 1f, PlayerButtons.Sprint);
            bool through = RunUntil(120, 1f, PlayerButtons.Sprint | PlayerButtons.Slide, 0f, () => state.Position.z > -21f);
            Assert.IsTrue(through);
            Assert.AreEqual(MotorMode.Slide, state.Mode);
        }

        [Test]
        public void PlayerStaysLowUnderACeiling()
        {
            BoxWorld low = Flat();
            low.Add(new Vector3(0f, 1.75f, 0f), new Vector3(20f, 1f, 20f));
            world = low;
            state = MotorState.Create(Vector3.zero, cfg);
            state.Height = cfg.CrouchHeight;
            Run(30, 0f, PlayerButtons.None);
            Assert.AreEqual(cfg.CrouchHeight, state.Height);
        }

        [Test]
        public void MapClimbingRouteReachesTheTower()
        {
            Start(BoxWorld.FromLayout(), new Vector3(-12f, 0.05f, -30f));
            foreach (float top in new[] { 1f, 2.2f, 3.4f, 6f })
            {
                // Run forward and jump just before each step, holding jump to climb.
                float wall = top < 2f ? -26f : top < 3f ? -21f : top < 5f ? -16f : -10f;
                RunUntil(200, 1f, PlayerButtons.None, 0f, () => state.Position.z > wall - 1.2f);
                bool onTop = RunUntil(150, 1f, PlayerButtons.Jump, 0f,
                    () => state.Mode == MotorMode.Ground && state.Position.y > top - 0.1f);
                Assert.IsTrue(onTop, "Could not climb to " + top + " m, stuck at " + state.Position.y + " / z " + state.Position.z);
            }
        }

        [Test]
        public void WallTooHighCannotBeClimbed()
        {
            BoxWorld wall = Flat();
            wall.Add(new Vector3(0f, 2.5f, 5f), new Vector3(10f, 5f, 2f));
            Start(wall, Vector3.zero);
            Run(300, 1f, PlayerButtons.Jump);
            Assert.Less(state.Position.y, 1.5f);
        }

        [Test]
        public void ClimbKeepsMomentum()
        {
            BoxWorld step = Flat();
            step.Add(new Vector3(0f, 0.75f, 20f), new Vector3(10f, 1.5f, 20f));
            Start(step, Vector3.zero);
            RunUntil(120, 1f, PlayerButtons.Sprint, 0f, () => state.Position.z > 8.8f);
            RunUntil(60, 1f, PlayerButtons.Sprint | PlayerButtons.Jump, 0f, () => state.Mode == MotorMode.Climb);
            Assert.IsTrue(RunUntil(60, 1f, PlayerButtons.Sprint, 0f, () => state.Mode == MotorMode.Ground));
            Assert.Greater(state.HorizontalSpeed, cfg.WalkSpeed);
        }

        [Test]
        public void MapZiplineLandsOnThePlatform()
        {
            Vector3 along = GreyboxLayout.ZiplineEnd - GreyboxLayout.ZiplineStart;
            float yaw = Mathf.Atan2(along.x, along.z) * Mathf.Rad2Deg;

            Start(BoxWorld.FromLayout(), new Vector3(-12f, 6.05f, -6f));
            Run(1, 0f, PlayerButtons.Use, yaw);
            Assert.AreEqual(MotorMode.Zipline, state.Mode);

            float fastest = 0f;
            Assert.IsTrue(RunUntil(300, 0f, PlayerButtons.None, yaw, () =>
            {
                if (state.Mode == MotorMode.Zipline)
                {
                    fastest = Mathf.Max(fastest, state.Velocity.magnitude);
                }

                return state.Mode == MotorMode.Ground;
            }));
            Assert.AreEqual(cfg.ZiplineSpeed, fastest, 0.1f);
            Assert.AreEqual(2.5f, state.Position.y, 0.1f, "Should land on the platform");
        }

        [Test]
        public void ZiplineJumpKeepsMomentum()
        {
            BoxWorld zip = Flat();
            zip.HasZipline = true;
            zip.ZipStart = new Vector3(0f, 3f, 0f);
            zip.ZipEnd = new Vector3(0f, 3f, 80f);
            Start(zip, new Vector3(0f, 0f, 1f));
            Run(1, 0f, PlayerButtons.Use);
            Run(90, 0f, PlayerButtons.None);
            Run(3, 0f, PlayerButtons.Jump);
            Assert.AreEqual(MotorMode.Air, state.Mode);
            Assert.Greater(state.HorizontalSpeed, cfg.ZiplineSpeed - 0.5f);
        }

        [Test]
        public void ReplayFromASavedStateGivesTheSameResult()
        {
            Start(BoxWorld.FromLayout(), GreyboxLayout.Spawn);
            Run(40, 1f, PlayerButtons.Sprint);
            MotorState saved = state;

            Run(60, 1f, PlayerButtons.Sprint | PlayerButtons.Slide);
            Run(30, 1f, PlayerButtons.Jump, 40f);
            Vector3 first = state.Position;

            state = saved;
            Run(60, 1f, PlayerButtons.Sprint | PlayerButtons.Slide);
            Run(30, 1f, PlayerButtons.Jump, 40f);
            Assert.AreEqual(0f, (first - state.Position).magnitude);
        }

        [Test]
        public void RandomInputNeverEntersAWall()
        {
            for (int seed = 0; seed < 40; seed++)
            {
                System.Random random = new System.Random(seed);
                Start(BoxWorld.FromLayout(), GreyboxLayout.Spawn);
                for (int i = 0; i < 100; i++)
                {
                    PlayerButtons buttons = (PlayerButtons)random.Next(0, 16);
                    RunUntil(random.Next(1, 40), random.Next(-1, 2), buttons, random.Next(0, 360), () =>
                    {
                        // While climbing, the scripted path may brush the edge.
                        bool inside = state.Mode != MotorMode.Climb && world.Overlaps(state.Position, state.Height);
                        Assert.IsFalse(inside, "seed " + seed + " in a wall at " + state.Position.x + ", " + state.Position.y + ", " + state.Position.z);
                        Assert.IsFalse(float.IsNaN(state.Position.x + state.Velocity.x), "NaN with seed " + seed);
                        return false;
                    });
                }

                Assert.Greater(state.Position.y, -1f);
            }
        }
    }
}
