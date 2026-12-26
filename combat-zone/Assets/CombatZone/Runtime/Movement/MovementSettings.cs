using System;

namespace CombatZone
{
    /// <summary>Movement tuning. Distances in metres, times in seconds.</summary>
    [Serializable]
    public class MovementSettings
    {
        public float StandHeight = 1.8f;
        public float CrouchHeight = 1.1f;
        public float EyeBelowTop = 0.15f;
        public float EyeMoveSpeed = 6f;

        public float WalkSpeed = 4.8f;
        public float SprintSpeed = 7.6f;
        public float CrouchSpeed = 2.6f;
        public float GroundAcceleration = 60f;
        public float GroundBraking = 45f;
        // How slowly speed above the normal limit fades while the player keeps moving.
        public float MomentumDecay = 5f;

        public float Gravity = 22f;
        public float JumpHeight = 1.2f;
        public float MaxFallSpeed = 40f;
        public float AirAcceleration = 14f;
        public float JumpBufferTime = 0.12f;
        public float CoyoteTime = 0.1f;

        public float SlideMinSpeed = 5.5f;
        public float SlideStopSpeed = 3f;
        public float SlideBoost = 2f;
        public float SlideMaxBoostedSpeed = 11.5f;
        public float SlideFriction = 4.5f;
        public float SlideSteering = 6f;
        public float SlideBoostCooldown = 1.2f;

        public float ClimbMinHeight = 0.6f;
        public float ClimbMaxHeight = 2.4f;
        public float ClimbBaseTime = 0.2f;
        public float ClimbTimePerMetre = 0.12f;
        public float ClimbMinExitSpeed = 3f;
        public float ClimbSpeedKept = 0.85f;

        public float ZiplineGrabRadius = 2.2f;
        public float ZiplineGrabHeight = 1.6f;
        public float ZiplineHang = 2.1f;
        public float ZiplineSpeed = 14f;
        public float ZiplineAcceleration = 18f;
        public float ZiplineCooldown = 0.5f;
        public float ZiplineExitJump = 5f;
    }
}
