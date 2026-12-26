using UnityEngine;

namespace CombatZone
{
    /// <summary>Local player: turns the input into commands and draws the first-person view.</summary>
    [RequireComponent(typeof(CombatActor))]
    public class PlayerController : MonoBehaviour
    {
        private const float MaxPitch = 88f;

        public Camera View;
        // Only set in the training scene, where the player may go back to the start at any time.
        public TrainingDirector Training;
        public TouchScreen Touch;
        public float MouseSensitivity = 0.08f;
        // Degrees for a finger movement of one screen height.
        public float TouchSensitivity = 170f;
        public float StickSpeed = 190f;
        public float FieldOfView = 80f;

        private CombatActor actor;
        private PlayerInputReader input;
        private float yaw;
        private float pitch;
        private int tick;
        private bool menuOpen;

        public CombatActor Actor
        {
            get { return actor; }
        }

        public bool Paused { get; private set; }

        public bool MapHeld
        {
            get { return input.MapHeld; }
        }

        public bool ScoreboardHeld
        {
            get { return input.ScoreboardHeld; }
        }

        private void Awake()
        {
            actor = GetComponent<CombatActor>();
            actor.Spawned += OnSpawned;
            input = new PlayerInputReader();
        }

        private void Start()
        {
            if (Touch != null && Touch.Active)
            {
                input.Touch = Touch.Controls;
            }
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
            Time.timeScale = 1f;
        }

        private void OnDestroy()
        {
            actor.Spawned -= OnSpawned;
            input.Dispose();
        }

        private void OnApplicationFocus(bool focused)
        {
            if (!focused && input != null)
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

            if (Paused || menuOpen)
            {
                return;
            }

            input.Poll();
            if (actor.Alive)
            {
                UpdateLook();
            }

            if (Training != null && input.RespawnPressed)
            {
                Training.Respawn();
            }
        }

        private void FixedUpdate()
        {
            Vector2 recoil = actor.Weapon.State.Recoil;
            actor.Step(new PlayerCommand
            {
                Tick = tick++,
                Move = input.Move,
                Yaw = yaw + recoil.x,
                Pitch = Mathf.Clamp(pitch - recoil.y, -MaxPitch, MaxPitch),
                Buttons = input.ReadButtons()
            });
        }

        private void LateUpdate()
        {
            PlayerWeapon weapon = actor.Weapon;
            Vector2 recoil = weapon.State.Recoil;
            float viewPitch = Mathf.Clamp(pitch - recoil.y, -MaxPitch, MaxPitch);

            // After an elimination, the view stays where the player fell.
            actor.GetSmoothed(out Vector3 feet, out float eye);
            View.transform.SetPositionAndRotation(feet + Vector3.up * eye, Quaternion.Euler(viewPitch, yaw + recoil.x, 0f));
            View.fieldOfView = Mathf.Lerp(FieldOfView, weapon.Stats.AimFieldOfView, weapon.State.AimBlend);
        }

        private void UpdateLook()
        {
            // Mouse counts are already "per frame"; a stick gives a speed, so it needs the frame time.
            Vector2 look = input.MouseLook * MouseSensitivity + input.StickLook * (StickSpeed * Time.deltaTime)
                + input.TouchLook * TouchSensitivity;
            look *= View.fieldOfView / FieldOfView;
            look = actor.Weapon.AbsorbRecoil(look);
            yaw = Mathf.Repeat(yaw + look.x, 360f);
            pitch = Mathf.Clamp(pitch - look.y, -MaxPitch, MaxPitch);
        }

        private void OnSpawned(CombatActor spawned)
        {
            yaw = spawned.SpawnYaw;
            pitch = 0f;
            input.ClearTaps();
        }

        /// <summary>Frees the mouse for a menu without pausing the game.</summary>
        public void SetMenuOpen(bool open)
        {
            menuOpen = open;
            input.ClearTaps();
            SetCursorLocked(!open && !Paused);
        }

        public void TogglePause()
        {
            SetPaused(!Paused);
        }

        private void SetPaused(bool paused)
        {
            Paused = paused;
            // Offline only: the whole match waits. Online, pausing will just open the menu.
            Time.timeScale = paused ? 0f : 1f;
            input.ClearTaps();
            SetCursorLocked(!paused && !menuOpen);
        }

        private static void SetCursorLocked(bool locked)
        {
            Cursor.lockState = locked ? CursorLockMode.Locked : CursorLockMode.None;
            Cursor.visible = !locked;
        }
    }
}
