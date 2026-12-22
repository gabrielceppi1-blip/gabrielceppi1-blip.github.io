using System;
using UnityEngine;
using UnityEngine.InputSystem;

namespace CombatZone
{
    /// <summary>
    /// Keyboard, mouse and gamepad. Key bindings follow the physical position of the keys:
    /// "w" is the Z key on a French keyboard. Touch is added when a TouchScreen is active.
    /// </summary>
    public sealed class PlayerInputReader : IDisposable
    {
        private readonly InputActionMap map = new InputActionMap("Player");
        private readonly InputAction move;
        private readonly InputAction mouseLook;
        private readonly InputAction stickLook;
        private readonly InputAction pause;
        private readonly InputAction respawn;
        private readonly InputAction scoreboard;
        private readonly InputAction showMap;
        private readonly InputAction[] actions;
        private readonly PlayerButtons[] flags;

        // Taps shorter than a simulation tick are remembered until the next tick reads them.
        private PlayerButtons tapped;
        private PlayerButtons touchBefore;

        public PlayerInputReader()
        {
            move = map.AddAction("Move", InputActionType.Value);
            move.AddCompositeBinding("2DVector")
                .With("Up", "<Keyboard>/w").With("Down", "<Keyboard>/s")
                .With("Left", "<Keyboard>/a").With("Right", "<Keyboard>/d");
            move.AddBinding("<Gamepad>/leftStick");

            mouseLook = map.AddAction("MouseLook", InputActionType.Value, "<Mouse>/delta");
            stickLook = map.AddAction("StickLook", InputActionType.Value, "<Gamepad>/rightStick");
            pause = Button("Pause", "<Keyboard>/escape", "<Gamepad>/start");
            respawn = Button("Respawn", "<Keyboard>/t", "<Gamepad>/select");

            scoreboard = Button("Scoreboard", "<Keyboard>/tab", "<Gamepad>/dpad/up");

            // "semicolon" is the M key on a French keyboard, "m" is the one on the others.
            showMap = Button("Map", "<Keyboard>/semicolon", "<Keyboard>/m", "<Gamepad>/dpad/right");

            actions = new[]
            {
                Button("Jump", "<Keyboard>/space", "<Gamepad>/buttonSouth"),
                Button("Sprint", "<Keyboard>/leftShift", "<Gamepad>/leftStickPress"),
                Button("Slide", "<Keyboard>/c", "<Keyboard>/leftCtrl", "<Gamepad>/buttonEast"),
                Button("Use", "<Keyboard>/e", "<Gamepad>/buttonNorth"),
                Button("Fire", "<Mouse>/leftButton", "<Gamepad>/rightTrigger"),
                Button("Aim", "<Mouse>/rightButton", "<Gamepad>/leftTrigger"),
                Button("Reload", "<Keyboard>/r", "<Gamepad>/buttonWest"),
                Button("Heal", "<Keyboard>/h", "<Gamepad>/dpad/down"),
                Button("Gadget", "<Keyboard>/g", "<Gamepad>/rightShoulder")
            };

            flags = new[]
            {
                PlayerButtons.Jump, PlayerButtons.Sprint, PlayerButtons.Slide, PlayerButtons.Use,
                PlayerButtons.Fire, PlayerButtons.Aim, PlayerButtons.Reload,
                PlayerButtons.Heal, PlayerButtons.Gadget
            };
        }

        /// <summary>Null when there is no touch screen in use.</summary>
        public TouchControls Touch { get; set; }

        public Vector2 Move
        {
            get
            {
                Vector2 value = move.ReadValue<Vector2>();
                return Vector2.ClampMagnitude(Touch != null ? value + Touch.Move : value, 1f);
            }
        }

        /// <summary>Finger movement since the last frame, in screen heights.</summary>
        public Vector2 TouchLook
        {
            get { return Touch != null ? Touch.LookDelta : Vector2.zero; }
        }

        /// <summary>Mouse movement since the last frame, in counts.</summary>
        public Vector2 MouseLook
        {
            get { return mouseLook.ReadValue<Vector2>(); }
        }

        public Vector2 StickLook
        {
            get { return stickLook.ReadValue<Vector2>(); }
        }

        public bool PausePressed
        {
            get { return pause.WasPressedThisFrame(); }
        }

        public bool RespawnPressed
        {
            get { return respawn.WasPressedThisFrame(); }
        }

        public bool ScoreboardHeld
        {
            get { return scoreboard.IsPressed(); }
        }

        public bool MapHeld
        {
            get { return showMap.IsPressed(); }
        }

        public void Enable()
        {
            map.Enable();
        }

        public void Disable()
        {
            tapped = PlayerButtons.None;
            map.Disable();
        }

        public void Dispose()
        {
            map.Dispose();
        }

        /// <summary>Call once per rendered frame.</summary>
        public void Poll()
        {
            for (int i = 0; i < actions.Length; i++)
            {
                if (actions[i].WasPressedThisFrame())
                {
                    tapped |= flags[i];
                }
            }

            if (Touch != null)
            {
                tapped |= Touch.Held & ~touchBefore;
                touchBefore = Touch.Held;
            }
        }

        /// <summary>Call once per simulation tick.</summary>
        public PlayerButtons ReadButtons()
        {
            PlayerButtons buttons = tapped;
            if (Touch != null)
            {
                buttons |= Touch.Held;
            }

            tapped = PlayerButtons.None;

            for (int i = 0; i < actions.Length; i++)
            {
                if (actions[i].IsPressed())
                {
                    buttons |= flags[i];
                }
            }

            return buttons;
        }

        public void ClearTaps()
        {
            tapped = PlayerButtons.None;
        }

        private InputAction Button(string name, params string[] bindings)
        {
            InputAction action = map.AddAction(name, InputActionType.Button);
            foreach (string binding in bindings)
            {
                action.AddBinding(binding);
            }

            return action;
        }
    }
}
