using System;
using System.Collections.Generic;
using UnityEngine;

namespace CombatZone
{
    /// <summary>What a bot knows during one tick.</summary>
    public struct BotSenses
    {
        public MotorState Motor;
        public WeaponState Weapon;
        public bool TargetVisible;
        public Vector3 TargetPoint;
    }

    /// <summary>
    /// Decides what a bot does. The only output is a PlayerCommand, like a human player's input.
    /// No scene access, so it can be tested and later run on the server.
    /// </summary>
    public class BotBrain
    {
        private const float ArriveDistance = 0.7f;
        private const float StuckTime = 1f;
        private const float FreeTime = 0.5f;
        private const float AimDownSightsDistance = 14f;

        private readonly BotSettings settings;
        private readonly INavMap graph;
        private readonly System.Random random;
        private readonly List<int> path = new List<int>();

        private float yaw;
        private float pitch;
        private int pathIndex;
        private float visibleFor;
        private float sinceSeen;
        private bool investigate;
        private Vector3 lastKnown;
        private float strafeSide = 1f;
        private float strafeLeft;
        private float burstClock;
        private float errorAngle;
        private float stuckClock;
        private Vector3 stuckOrigin;
        private float freeLeft;
        private int objective = -1;

        public BotBrain(BotSettings settings, INavMap graph, int seed)
        {
            this.settings = settings;
            this.graph = graph;
            random = new System.Random(seed);
        }

        public float Yaw
        {
            get { return yaw; }
        }

        public void Reset(float facing)
        {
            yaw = facing;
            pitch = 0f;
            path.Clear();
            pathIndex = 0;
            visibleFor = 0f;
            sinceSeen = settings.MemoryTime;
            investigate = false;
            stuckClock = 0f;
            freeLeft = 0f;
        }

        /// <summary>A bot that is hit turns towards the shooter, like a player would.</summary>
        public void OnDamaged(Vector3 attackerPosition)
        {
            Investigate(attackerPosition);
            sinceSeen = 0f;
        }

        public void SetPathTo(int from, int goal)
        {
            graph.FindPath(from, goal, path);
            pathIndex = 0;
        }

        public bool InFight
        {
            get { return visibleFor > 0f; }
        }

        /// <summary>Gives the bot a place to go to and stay at, instead of patrolling.</summary>
        public void SetObjective(Vector3 point)
        {
            int node = graph.Nearest(point);
            if (node != objective)
            {
                objective = node;
                path.Clear();
                pathIndex = 0;
            }
        }

        public bool HasPath
        {
            get { return pathIndex < path.Count; }
        }

        public bool CanSee(Vector3 eye, Vector3 target)
        {
            Vector3 d = target - eye;
            float distance = d.magnitude;
            if (distance > settings.ViewDistance)
            {
                return false;
            }

            // Very close, a bot also notices what is behind it.
            return distance < 4f || Mathf.Abs(AngleDelta(yaw, YawTo(d))) < settings.ViewAngle * 0.5f;
        }

        public PlayerCommand Think(in BotSenses senses, int tick, float dt)
        {
            PlayerCommand cmd = new PlayerCommand { Tick = tick };
            UpdateMemory(senses, dt);

            Vector3 move = Vector3.zero;
            bool special = OnSpecialLink();
            if (visibleFor > 0f && !special && senses.Motor.Mode != MotorMode.Zipline)
            {
                Aim(senses, dt);
                Fight(ref cmd, senses, ref move, dt);
                // The fight may have led the bot away from its path.
                path.Clear();
                pathIndex = 0;
                stuckClock = 0f;
            }
            else
            {
                Travel(ref cmd, senses, ref move, dt);
            }

            if (senses.Weapon.Ammo == 0 || (visibleFor <= 0f && senses.Weapon.Ammo < 12))
            {
                cmd.Buttons |= PlayerButtons.Reload;
            }

            Vector2 recoil = senses.Weapon.Recoil * (1f - settings.RecoilControl);
            cmd.Yaw = yaw + recoil.x;
            cmd.Pitch = pitch - recoil.y;
            cmd.Move = ToLocal(move, cmd.Yaw);
            return cmd;
        }

        // ---------- Fighting ----------

        private void UpdateMemory(in BotSenses senses, float dt)
        {
            if (senses.TargetVisible)
            {
                if (visibleFor <= 0f)
                {
                    errorAngle = Range(0f, 360f);
                    burstClock = 0f;
                }

                visibleFor += dt;
                sinceSeen = 0f;
                lastKnown = senses.TargetPoint;
                return;
            }

            if (visibleFor > 0f)
            {
                visibleFor = 0f;
                Investigate(lastKnown);
            }

            sinceSeen += dt;
        }

        private void Investigate(Vector3 point)
        {
            lastKnown = point;
            investigate = true;
            path.Clear();
            pathIndex = 0;
        }

        private void Aim(in BotSenses senses, float dt)
        {
            Vector3 eye = senses.Motor.Position + Vector3.up * senses.Motor.EyeHeight;
            Vector3 d = senses.TargetPoint - eye;

            // The error drifts around the target and shrinks while the bot tracks it.
            float settled = Mathf.Clamp01(visibleFor / settings.SettleTime);
            float error = Mathf.Lerp(settings.StartError, settings.SettledError, settled);
            errorAngle += 140f * dt;
            float r = errorAngle * Mathf.Deg2Rad;

            Turn(YawTo(d) + Mathf.Cos(r) * error, PitchTo(d) + Mathf.Sin(r) * error * 0.6f, dt);
        }

        private void Fight(ref PlayerCommand cmd, in BotSenses senses, ref Vector3 move, float dt)
        {
            Vector3 d = senses.TargetPoint - senses.Motor.Position;
            Vector3 flat = new Vector3(d.x, 0f, d.z);
            float distance = flat.magnitude;
            Vector3 towards = flat.normalized;

            strafeLeft -= dt;
            if (strafeLeft <= 0f)
            {
                strafeLeft = Range(0.6f, 1.4f);
                strafeSide = -strafeSide;
            }

            float advance = distance > 22f ? 0.8f : distance < 6f ? -0.7f : 0f;
            move = new Vector3(towards.z, 0f, -towards.x) * strafeSide + towards * advance;

            if (distance > AimDownSightsDistance)
            {
                cmd.Buttons |= PlayerButtons.Aim;
            }

            if (visibleFor < settings.ReactionTime)
            {
                return;
            }

            burstClock += dt;
            if (burstClock > settings.BurstTime + settings.PauseTime)
            {
                burstClock = 0f;
            }

            bool onTarget = Mathf.Abs(AngleDelta(yaw, YawTo(d))) < settings.StartError + 2f;
            if (burstClock < settings.BurstTime && onTarget)
            {
                cmd.Buttons |= PlayerButtons.Fire;
            }
        }

        // ---------- Travelling ----------

        private bool OnSpecialLink()
        {
            return pathIndex > 0 && pathIndex < path.Count
                && graph.KindOf(path[pathIndex - 1], path[pathIndex]) != NavLinkKind.Walk;
        }

        private void Travel(ref PlayerCommand cmd, in BotSenses senses, ref Vector3 move, float dt)
        {
            Vector3 position = senses.Motor.Position;
            if (senses.Motor.Mode == MotorMode.Zipline)
            {
                stuckClock = 0f;
                return;
            }

            if (HasPath && Arrived(position, graph.Node(path[pathIndex])))
            {
                pathIndex++;
            }

            if (!HasPath)
            {
                ChooseGoal(position);
            }

            if (!HasPath)
            {
                // At the objective: stay there and look around.
                stuckClock = 0f;
                Turn(yaw + 60f, 0f, dt * 0.3f);
                return;
            }

            NavLinkKind kind = pathIndex > 0 ? graph.KindOf(path[pathIndex - 1], path[pathIndex]) : NavLinkKind.Walk;
            Vector3 d = graph.Node(path[pathIndex]) - position;
            Vector3 direction = new Vector3(d.x, 0f, d.z).normalized;
            float wantedYaw = YawTo(d);

            // Just after losing sight of someone, keep watching that direction while moving.
            bool watching = kind == NavLinkKind.Walk && sinceSeen < 1.2f;
            Turn(watching ? YawTo(lastKnown - position) : wantedYaw, 0f, dt);
            bool aligned = Mathf.Abs(AngleDelta(yaw, wantedYaw)) < 12f;

            if (kind == NavLinkKind.Walk)
            {
                move = direction;
                if (!watching && aligned)
                {
                    cmd.Buttons |= PlayerButtons.Sprint;
                }
            }
            else if (kind == NavLinkKind.Climb)
            {
                Climb(ref cmd, senses, aligned, direction, ref move);
            }
            else if (aligned && cmd.Tick % 10 == 0)
            {
                cmd.Buttons |= PlayerButtons.Use;
            }

            LeaveStuckSpot(ref cmd, position, direction, ref move, dt);
        }

        private static void Climb(ref PlayerCommand cmd, in BotSenses senses, bool aligned, Vector3 direction, ref Vector3 move)
        {
            bool inAir = senses.Motor.Mode == MotorMode.Air || senses.Motor.Mode == MotorMode.Climb;
            if (!aligned && !inAir)
            {
                return;
            }

            move = direction;
            cmd.Buttons |= PlayerButtons.Sprint;
            // A jump needs a new press each time; in the air, holding it grabs the ledge.
            if (inAir || cmd.Tick % 6 < 3)
            {
                cmd.Buttons |= PlayerButtons.Jump;
            }
        }

        private void ChooseGoal(Vector3 position)
        {
            int from = graph.Nearest(position);
            int goal = investigate && sinceSeen < settings.MemoryTime ? graph.Nearest(lastKnown)
                : objective >= 0 ? objective : random.Next(graph.Count);
            investigate = false;
            pathIndex = 0;

            if (goal == from && goal == objective)
            {
                path.Clear();
                if (!Arrived(position, graph.Node(goal)))
                {
                    path.Add(goal);
                }

                return;
            }

            if (goal == from)
            {
                goal = (from + 1 + random.Next(graph.Count - 1)) % graph.Count;
            }

            if (!graph.FindPath(from, goal, path))
            {
                path.Add(from);
            }

            pathIndex = 0;
        }

        private void LeaveStuckSpot(ref PlayerCommand cmd, Vector3 position, Vector3 direction, ref Vector3 move, float dt)
        {
            if (freeLeft > 0f)
            {
                freeLeft -= dt;
                move = new Vector3(direction.z, 0f, -direction.x) * strafeSide - direction * 0.5f;
                if (cmd.Tick % 20 < 10)
                {
                    cmd.Buttons |= PlayerButtons.Jump;
                }

                return;
            }

            stuckClock += dt;
            if ((position - stuckOrigin).magnitude > 0.8f)
            {
                stuckOrigin = position;
                stuckClock = 0f;
            }
            else if (stuckClock > StuckTime)
            {
                stuckClock = 0f;
                freeLeft = FreeTime;
                strafeSide = -strafeSide;
                path.Clear();
                ChooseGoal(position);
            }
        }

        private static bool Arrived(Vector3 position, Vector3 node)
        {
            Vector3 d = node - position;
            return new Vector3(d.x, 0f, d.z).magnitude < ArriveDistance && Mathf.Abs(d.y) < 1f;
        }

        // ---------- Angles ----------

        private void Turn(float wantedYaw, float wantedPitch, float dt)
        {
            float step = settings.TurnSpeed * dt;
            yaw = Wrap(yaw + Mathf.Clamp(AngleDelta(yaw, wantedYaw), -step, step));
            pitch = Mathf.MoveTowards(pitch, wantedPitch, step);
        }

        private static Vector2 ToLocal(Vector3 move, float facing)
        {
            Vector3 forward = PlayerMotor.Forward(facing);
            float x = move.x * forward.z - move.z * forward.x;
            float y = move.x * forward.x + move.z * forward.z;
            float length = Mathf.Sqrt(x * x + y * y);
            return length > 1f ? new Vector2(x / length, y / length) : new Vector2(x, y);
        }

        private static float YawTo(Vector3 d)
        {
            return Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg;
        }

        private static float PitchTo(Vector3 d)
        {
            return -Mathf.Atan2(d.y, new Vector3(d.x, 0f, d.z).magnitude) * Mathf.Rad2Deg;
        }

        private static float AngleDelta(float from, float to)
        {
            return Wrap(to - from);
        }

        private static float Wrap(float angle)
        {
            angle %= 360f;
            return angle > 180f ? angle - 360f : angle < -180f ? angle + 360f : angle;
        }

        private float Range(float min, float max)
        {
            return min + (float)random.NextDouble() * (max - min);
        }
    }
}
