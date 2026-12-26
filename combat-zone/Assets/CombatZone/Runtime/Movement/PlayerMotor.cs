using UnityEngine;

namespace CombatZone
{
    /// <summary>
    /// Movement rules. One call = one fixed tick. No Input, Time or scene access here:
    /// the same state and command must give the same result on the client and the server.
    /// </summary>
    public static class PlayerMotor
    {
        private const float GroundStick = 2f;
        private const float ZiplineBlockedDistance = 0.75f;

        public static void Step(ref MotorState s, in PlayerCommand cmd, MovementSettings cfg, IMotorWorld world, float dt)
        {
            if (world.Position != s.Position)
            {
                world.Teleport(s.Position);
            }

            world.SetHeight(s.Height);

            PlayerButtons pressed = cmd.Buttons & ~s.PreviousButtons;
            s.PreviousButtons = cmd.Buttons;

            s.JumpBuffer = (pressed & PlayerButtons.Jump) != 0 ? cfg.JumpBufferTime : Mathf.Max(0f, s.JumpBuffer - dt);
            s.Coyote = Mathf.Max(0f, s.Coyote - dt);
            s.SlideBoostCooldown = Mathf.Max(0f, s.SlideBoostCooldown - dt);
            s.ZiplineCooldown = Mathf.Max(0f, s.ZiplineCooldown - dt);

            bool usePressed = (pressed & PlayerButtons.Use) != 0;

            if (s.Mode == MotorMode.Climb)
            {
                StepClimb(ref s, cmd, world, dt);
            }
            else if (s.Mode == MotorMode.Zipline)
            {
                StepZipline(ref s, cfg, world, usePressed, dt);
            }
            else if (!(usePressed && TryGrabZipline(ref s, cmd, cfg, world))
                     && !TryStartClimb(ref s, cmd, cfg, world))
            {
                StepFree(ref s, cmd, cfg, world, dt);
            }

            float targetEye = s.Height - cfg.EyeBelowTop;
            s.EyeHeight = Mathf.MoveTowards(s.EyeHeight, targetEye, cfg.EyeMoveSpeed * dt);
        }

        public static Vector3 Forward(float yaw)
        {
            float r = yaw * Mathf.Deg2Rad;
            return new Vector3(Mathf.Sin(r), 0f, Mathf.Cos(r));
        }

        public static Vector3 Direction(float yaw, float pitch)
        {
            float p = pitch * Mathf.Deg2Rad;
            Vector3 flat = Forward(yaw) * Mathf.Cos(p);
            return new Vector3(flat.x, -Mathf.Sin(p), flat.z);
        }

        private static Vector3 WishDirection(in PlayerCommand cmd)
        {
            Vector3 forward = Forward(cmd.Yaw);
            Vector3 right = new Vector3(forward.z, 0f, -forward.x);
            Vector3 wish = forward * cmd.Move.y + right * cmd.Move.x;
            return wish.sqrMagnitude > 1f ? wish.normalized : wish;
        }

        // ---------- Ground, air and slide ----------

        private static void StepFree(ref MotorState s, in PlayerCommand cmd, MovementSettings cfg, IMotorWorld world, float dt)
        {
            Vector3 wish = WishDirection(cmd);
            bool slideHeld = cmd.Has(PlayerButtons.Slide);
            bool grounded = s.Mode != MotorMode.Air;

            if (s.Mode == MotorMode.Ground && slideHeld && s.Height > cfg.CrouchHeight && s.HorizontalSpeed >= cfg.SlideMinSpeed)
            {
                StartSlide(ref s, cfg);
            }
            else if (s.Mode == MotorMode.Slide && (!slideHeld || s.HorizontalSpeed < cfg.SlideStopSpeed))
            {
                s.Mode = MotorMode.Ground;
            }

            UpdateHeight(ref s, cfg, world, slideHeld);

            bool canJump = grounded || s.Coyote > 0f;
            if (s.JumpBuffer > 0f && canJump && world.HasHeadroom(s.Height + 0.2f))
            {
                s.JumpBuffer = 0f;
                s.Coyote = 0f;
                s.Velocity.y = Mathf.Sqrt(2f * cfg.Gravity * cfg.JumpHeight);
                s.Mode = MotorMode.Air;
                grounded = false;
            }

            Vector3 horizontal = new Vector3(s.Velocity.x, 0f, s.Velocity.z);

            if (s.Mode == MotorMode.Slide)
            {
                horizontal = SlideVelocity(horizontal, wish, cfg, world, dt);
            }
            else if (grounded)
            {
                horizontal = GroundVelocity(horizontal, wish, MaxGroundSpeed(s, cmd, cfg), cfg, dt);
            }
            else
            {
                horizontal = AirVelocity(horizontal, wish, cfg, dt);
                s.Velocity.y = Mathf.Max(s.Velocity.y - cfg.Gravity * dt, -cfg.MaxFallSpeed);
            }

            // On the ground, push down enough to follow slopes and steps without leaving the floor.
            float vertical = grounded ? -(horizontal.magnitude + GroundStick) : s.Velocity.y;
            Vector3 before = s.Position;
            MoveResult hit = world.Move(new Vector3(horizontal.x, vertical, horizontal.z) * dt);
            s.Position = world.Position;

            if (hit.Sides)
            {
                horizontal = LimitToRealMovement(horizontal, s.Position - before, dt);
            }

            s.Velocity.x = horizontal.x;
            s.Velocity.z = horizontal.z;

            if (hit.Above && s.Velocity.y > 0f)
            {
                s.Velocity.y = 0f;
            }

            if (hit.Below && s.Velocity.y <= 0f)
            {
                s.Velocity.y = 0f;
                if (s.Mode == MotorMode.Air)
                {
                    s.Mode = MotorMode.Ground;
                }
            }
            else if (grounded)
            {
                s.Mode = MotorMode.Air;
                s.Velocity.y = 0f;
                s.Coyote = cfg.CoyoteTime;
            }
        }

        private static void StartSlide(ref MotorState s, MovementSettings cfg)
        {
            s.Mode = MotorMode.Slide;
            float speed = s.HorizontalSpeed;

            // The boost has a cooldown and a ceiling, so repeating slides cannot give endless speed.
            if (s.SlideBoostCooldown <= 0f && speed < cfg.SlideMaxBoostedSpeed)
            {
                float boosted = Mathf.Min(speed + cfg.SlideBoost, cfg.SlideMaxBoostedSpeed);
                s.Velocity.x *= boosted / speed;
                s.Velocity.z *= boosted / speed;
                s.SlideBoostCooldown = cfg.SlideBoostCooldown;
            }
        }

        private static void UpdateHeight(ref MotorState s, MovementSettings cfg, IMotorWorld world, bool slideHeld)
        {
            bool wantsLow = s.Mode == MotorMode.Slide || (slideHeld && s.Mode == MotorMode.Ground);
            float height = s.Height;

            if (wantsLow)
            {
                height = cfg.CrouchHeight;
            }
            else if (s.Height < cfg.StandHeight && world.HasHeadroom(cfg.StandHeight))
            {
                height = cfg.StandHeight;
            }

            if (height != s.Height)
            {
                s.Height = height;
                world.SetHeight(height);
            }
        }

        private static float MaxGroundSpeed(in MotorState s, in PlayerCommand cmd, MovementSettings cfg)
        {
            if (s.Height < cfg.StandHeight)
            {
                return cfg.CrouchSpeed;
            }

            return cmd.Has(PlayerButtons.Sprint) && cmd.Move.y > 0.1f ? cfg.SprintSpeed : cfg.WalkSpeed;
        }

        private static Vector3 GroundVelocity(Vector3 v, Vector3 wish, float maxSpeed, MovementSettings cfg, float dt)
        {
            float speed = v.magnitude;

            // Faster than normal and still pushing the same way: keep the momentum, fade it slowly.
            if (speed > maxSpeed && Vector3.Dot(v, wish) > 0.5f * speed * wish.magnitude && wish.sqrMagnitude > 0.01f)
            {
                Vector3 direction = (v + wish * (cfg.GroundAcceleration * dt)).normalized;
                return direction * Mathf.Max(maxSpeed, speed - cfg.MomentumDecay * dt);
            }

            float rate = wish.sqrMagnitude > 0.01f ? cfg.GroundAcceleration : cfg.GroundBraking;
            return Vector3.MoveTowards(v, wish * maxSpeed, rate * dt);
        }

        private static Vector3 AirVelocity(Vector3 v, Vector3 wish, MovementSettings cfg, float dt)
        {
            // Steering in the air never adds speed above walking speed, and never removes earned speed.
            float limit = Mathf.Max(v.magnitude, cfg.WalkSpeed);
            return Vector3.ClampMagnitude(v + wish * (cfg.AirAcceleration * dt), limit);
        }

        private static Vector3 SlideVelocity(Vector3 v, Vector3 wish, MovementSettings cfg, IMotorWorld world, float dt)
        {
            float speed = v.magnitude;
            Vector3 steered = (v + wish * (cfg.SlideSteering * dt)).normalized * speed;
            steered = Vector3.MoveTowards(steered, Vector3.zero, cfg.SlideFriction * dt);

            if (world.ProbeGround(out Vector3 normal))
            {
                Vector3 downhill = new Vector3(normal.x, 0f, normal.z) * normal.y;
                steered += downhill * (cfg.Gravity * dt);
            }

            return steered;
        }

        private static Vector3 LimitToRealMovement(Vector3 horizontal, Vector3 moved, float dt)
        {
            Vector3 real = new Vector3(moved.x, 0f, moved.z) / dt;
            return real.sqrMagnitude < horizontal.sqrMagnitude ? real : horizontal;
        }

        // ---------- Climbing ----------

        private static bool TryStartClimb(ref MotorState s, in PlayerCommand cmd, MovementSettings cfg, IMotorWorld world)
        {
            bool inAir = s.Mode == MotorMode.Air;
            bool asksForClimb = inAir ? cmd.Has(PlayerButtons.Jump) : s.JumpBuffer > 0f;

            if (!asksForClimb || cmd.Move.y < 0.3f)
            {
                return false;
            }

            Vector3 forward = Forward(cmd.Yaw);
            if (!world.FindLedge(forward, cfg.ClimbMinHeight, cfg.ClimbMaxHeight, cfg.StandHeight, out Vector3 standPoint))
            {
                return false;
            }

            float rise = standPoint.y - s.Position.y;
            s.ClimbExitSpeed = Mathf.Max(cfg.ClimbMinExitSpeed, s.HorizontalSpeed * cfg.ClimbSpeedKept);
            s.ClimbStart = s.Position;
            s.ClimbEnd = standPoint;
            s.ClimbTime = 0f;
            s.ClimbDuration = cfg.ClimbBaseTime + cfg.ClimbTimePerMetre * rise;
            s.Mode = MotorMode.Climb;
            s.Velocity = Vector3.zero;
            s.JumpBuffer = 0f;
            s.Coyote = 0f;
            s.Height = cfg.StandHeight;
            world.SetHeight(s.Height);
            return true;
        }

        private static void StepClimb(ref MotorState s, in PlayerCommand cmd, IMotorWorld world, float dt)
        {
            s.ClimbTime += dt;
            float t = Mathf.Clamp01(s.ClimbTime / s.ClimbDuration);

            // Up first, then forward over the edge.
            float up = Mathf.Clamp01(t / 0.7f);
            float over = Mathf.Clamp01((t - 0.6f) / 0.4f);
            Vector3 position = Vector3.Lerp(s.ClimbStart, s.ClimbEnd, over);
            position.y = Mathf.Lerp(s.ClimbStart.y, s.ClimbEnd.y, up);

            world.Teleport(position);
            s.Position = world.Position;

            if (t >= 1f)
            {
                s.Mode = MotorMode.Ground;
                s.Velocity = Forward(cmd.Yaw) * s.ClimbExitSpeed;
            }
        }

        // ---------- Zipline ----------

        private static bool TryGrabZipline(ref MotorState s, in PlayerCommand cmd, MovementSettings cfg, IMotorWorld world)
        {
            if (s.ZiplineCooldown > 0f)
            {
                return false;
            }

            Vector3 hands = s.Position + Vector3.up * cfg.ZiplineGrabHeight;
            if (!world.FindZipline(hands, cfg.ZiplineGrabRadius, out int id, out float distance)
                || !world.GetZipline(id, out Vector3 a, out Vector3 b))
            {
                return false;
            }

            Vector3 along = (b - a).normalized;
            float direction = Vector3.Dot(Direction(cmd.Yaw, cmd.Pitch), along) >= 0f ? 1f : -1f;
            float carried = Mathf.Max(0f, Vector3.Dot(s.Velocity, along) * direction);

            s.Mode = MotorMode.Zipline;
            s.ZiplineId = id;
            s.ZiplineDistance = distance;
            s.ZiplineSpeed = direction * Mathf.Max(carried, 2f);
            s.ZiplineOffset = s.Position - HangPoint(a, along, distance, cfg);
            s.JumpBuffer = 0f;
            s.Height = cfg.StandHeight;
            world.SetHeight(s.Height);
            return true;
        }

        private static void StepZipline(ref MotorState s, MovementSettings cfg, IMotorWorld world, bool usePressed, float dt)
        {
            if (!world.GetZipline(s.ZiplineId, out Vector3 a, out Vector3 b))
            {
                LeaveZipline(ref s, cfg, 0f);
                return;
            }

            float length = (b - a).magnitude;
            Vector3 along = (b - a) / length;

            if (s.JumpBuffer > 0f || usePressed)
            {
                LeaveZipline(ref s, cfg, s.JumpBuffer > 0f ? cfg.ZiplineExitJump : 0f);
                return;
            }

            float target = s.ZiplineSpeed >= 0f ? cfg.ZiplineSpeed : -cfg.ZiplineSpeed;
            s.ZiplineSpeed = Mathf.MoveTowards(s.ZiplineSpeed, target, cfg.ZiplineAcceleration * dt);
            s.ZiplineDistance += s.ZiplineSpeed * dt;
            s.ZiplineOffset = Vector3.MoveTowards(s.ZiplineOffset, Vector3.zero, 10f * dt);
            s.Velocity = along * s.ZiplineSpeed;

            float clamped = Mathf.Clamp(s.ZiplineDistance, 0f, length);
            Vector3 wanted = HangPoint(a, along, clamped, cfg) + s.ZiplineOffset;
            world.Move(wanted - s.Position);
            s.Position = world.Position;

            bool reachedEnd = clamped != s.ZiplineDistance;
            bool blocked = (wanted - s.Position).magnitude > ZiplineBlockedDistance;
            if (blocked)
            {
                s.Velocity = Vector3.zero;
            }

            if (reachedEnd || blocked)
            {
                LeaveZipline(ref s, cfg, 0f);
            }
        }

        private static Vector3 HangPoint(Vector3 a, Vector3 along, float distance, MovementSettings cfg)
        {
            return a + along * distance - Vector3.up * cfg.ZiplineHang;
        }

        private static void LeaveZipline(ref MotorState s, MovementSettings cfg, float jump)
        {
            s.Mode = MotorMode.Air;
            s.ZiplineId = -1;
            s.ZiplineCooldown = cfg.ZiplineCooldown;
            s.JumpBuffer = 0f;
            s.Velocity.y += jump;
        }
    }
}
