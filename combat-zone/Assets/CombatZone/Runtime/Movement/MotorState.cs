using UnityEngine;

namespace CombatZone
{
    public enum MotorMode
    {
        Ground,
        Air,
        Slide,
        Climb,
        Zipline
    }

    /// <summary>
    /// Complete movement state. It is a plain struct so that it can be copied, sent over
    /// the network and replayed when client prediction is added.
    /// </summary>
    public struct MotorState
    {
        public Vector3 Position;
        public Vector3 Velocity;
        public MotorMode Mode;
        public PlayerButtons PreviousButtons;

        public float Height;
        public float EyeHeight;

        public float JumpBuffer;
        public float Coyote;
        public float SlideBoostCooldown;
        public float ZiplineCooldown;

        public Vector3 ClimbStart;
        public Vector3 ClimbEnd;
        public float ClimbTime;
        public float ClimbDuration;
        public float ClimbExitSpeed;

        public int ZiplineId;
        public float ZiplineDistance;
        public float ZiplineSpeed;
        public Vector3 ZiplineOffset;

        public float HorizontalSpeed
        {
            get { return new Vector3(Velocity.x, 0f, Velocity.z).magnitude; }
        }

        public static MotorState Create(Vector3 position, MovementSettings settings)
        {
            return new MotorState
            {
                Position = position,
                Mode = MotorMode.Air,
                Height = settings.StandHeight,
                EyeHeight = settings.StandHeight - settings.EyeBelowTop,
                ZiplineId = -1
            };
        }
    }
}
