using UnityEngine;

namespace CombatZone
{
    /// <summary>
    /// Offline player: reads input, runs movement and weapon at 60 ticks per second, and draws
    /// the view smoothly between ticks.
    /// </summary>
    [RequireComponent(typeof(CharacterController))]
    public class PlayerController : MonoBehaviour
    {
        private const float TickTime = 1f / 60f;
        private const float MaxPitch = 88f;
        private const float FallLimit = -20f;

        public MovementConfig Movement;
        public PlayerWeapon Weapon;
        public Camera View;
        public float MouseSensitivity = 0.08f;
        public float StickSpeed = 190f;
        public float FieldOfView = 80f;

        private PlayerInputReader input;
        private UnityMotorWorld world;
        private MotorState current;
        private MotorState previous;
        private Vector3 spawn;
        private float spawnYaw;
        private float yaw;
        private float pitch;
        private int tick;

        public MotorState Motor
        {
            get { return current; }
        }

        public bool Paused { get; private set; }

        private void Awake()
        {
            Time.fixedDeltaTime = TickTime;
            world = new UnityMotorWorld(GetComponent<CharacterController>());
            input = new PlayerInputReader();
            spawn = transform.position;
            spawnYaw = yaw = transform.eulerAngles.y;
            // The view yaw is applied to the camera only; the body stays upright and unrotated.
            transform.rotation = Quaternion.identity;
            Respawn();
        }

        private void OnEnable()
        {
            input.Enable();
            SetPaused(false);
        }

        private void OnDisable()
        {
            input.Disable();
            SetCursorLocked(false);
        }

        private void OnDestroy()
        {
            input.Dispose();
        }

        private void OnApplicationFocus(bool focused)
        {
            if (!focused)
            {
                SetPaused(true);
            }
        }

        private void Update()
        {
            if (input.PausePressed)
            {
                SetPaused(!Paused);
            }

            if (!Paused)
            {
                input.Poll();
                UpdateLook();

                if (input.RespawnPressed)
                {
                    Respawn();
                }
            }
        }

        private void FixedUpdate()
        {
            if (Paused)
            {
                return;
            }

            Vector2 recoil = Weapon.State.Recoil;
            PlayerCommand cmd = new PlayerCommand
            {
                Tick = tick++,
                Move = input.Move,
                Yaw = yaw + recoil.x,
                Pitch = Mathf.Clamp(pitch - recoil.y, -MaxPitch, MaxPitch),
                Buttons = input.ReadButtons()
            };

            previous = current;
            PlayerMotor.Step(ref current, cmd, Movement.Settings, world, TickTime);
            Weapon.Step(cmd, current, TickTime);

            if (current.Position.y < FallLimit)
            {
                Respawn();
            }
        }

        private void LateUpdate()
        {
            float blend = Paused ? 1f : Mathf.Clamp01((Time.time - Time.fixedTime) / TickTime);
            Vector3 feet = Vector3.Lerp(previous.Position, current.Position, blend);
            float eye = Mathf.Lerp(previous.EyeHeight, current.EyeHeight, blend);

            Vector2 recoil = Weapon.State.Recoil;
            float viewPitch = Mathf.Clamp(pitch - recoil.y, -MaxPitch, MaxPitch);
            View.transform.SetPositionAndRotation(feet + Vector3.up * eye, Quaternion.Euler(viewPitch, yaw + recoil.x, 0f));
            View.fieldOfView = Mathf.Lerp(FieldOfView, Weapon.Stats.AimFieldOfView, Weapon.State.AimBlend);
        }

        private void UpdateLook()
        {
            // Mouse counts are already "per frame"; a stick gives a speed, so it needs the frame time.
            Vector2 look = input.MouseLook * MouseSensitivity + input.StickLook * (StickSpeed * Time.deltaTime);
            look *= View.fieldOfView / FieldOfView;
            look = Weapon.AbsorbRecoil(look);
            yaw = Mathf.Repeat(yaw + look.x, 360f);
            pitch = Mathf.Clamp(pitch - look.y, -MaxPitch, MaxPitch);
        }

        private void Respawn()
        {
            current = previous = MotorState.Create(spawn, Movement.Settings);
            world.Teleport(spawn);
            yaw = spawnYaw;
            pitch = 0f;
            input.ClearTaps();
            Weapon.Refill();
        }

        private void SetPaused(bool paused)
        {
            Paused = paused;
            input.ClearTaps();
            SetCursorLocked(!paused);
        }

        private static void SetCursorLocked(bool locked)
        {
            Cursor.lockState = locked ? CursorLockMode.Locked : CursorLockMode.None;
            Cursor.visible = !locked;
        }
    }
}
