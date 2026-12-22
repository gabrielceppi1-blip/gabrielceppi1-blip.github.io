using System;
using UnityEngine;

namespace CombatZone
{
    [Serializable]
    public class TouchButton
    {
        public string Label;
        public PlayerButtons Action;
        public bool Toggle;
        // In screen heights: distance from the right edge, distance from the top, radius.
        public float FromRight;
        public float FromTop;
        public float Radius;

        public TouchButton(string label, PlayerButtons action, float fromRight, float fromTop, float radius, bool toggle = false)
        {
            Label = label;
            Action = action;
            FromRight = fromRight;
            FromTop = fromTop;
            Radius = radius;
            Toggle = toggle;
        }
    }

    [Serializable]
    public class TouchLayout
    {
        public TouchButton[] Buttons;

        public static TouchLayout Default()
        {
            return new TouchLayout
            {
                Buttons = new[]
                {
                    new TouchButton("TIR", PlayerButtons.Fire, 0.36f, 0.66f, 0.1f),
                    new TouchButton("VISER", PlayerButtons.Aim, 0.15f, 0.5f, 0.07f, true),
                    new TouchButton("SAUT", PlayerButtons.Jump, 0.14f, 0.72f, 0.08f),
                    new TouchButton("GLISSE", PlayerButtons.Slide, 0.25f, 0.89f, 0.07f),
                    new TouchButton("RECH.", PlayerButtons.Reload, 0.5f, 0.88f, 0.06f),
                    new TouchButton("ACTION", PlayerButtons.Use, 0.36f, 0.42f, 0.06f),
                    new TouchButton("SOIN", PlayerButtons.Heal, 0.62f, 0.9f, 0.05f),
                    new TouchButton("GADGET", PlayerButtons.Gadget, 0.5f, 0.74f, 0.05f)
                }
            };
        }
    }

    /// <summary>A finger on the screen, in screen heights from the top-left corner.</summary>
    public struct TouchPoint
    {
        public int Id;
        public Vector2 Position;
    }

    /// <summary>
    /// Turns fingers into movement, view and buttons. Each finger keeps the role it had when it
    /// landed. The left part of the screen is a stick that appears under the thumb.
    /// </summary>
    public class TouchControls
    {
        private const int MaxFingers = 10;
        private const int Stick = -1;
        private const int Look = -2;
        private const float StickRadius = 0.12f;
        // Pushing the stick well past its edge means sprint.
        private const float SprintPush = 1.35f;

        private struct Finger
        {
            public bool Down;
            public bool Seen;
            public int Id;
            public int Role;
            public Vector2 Origin;
            public Vector2 Last;
        }

        private readonly Finger[] fingers = new Finger[MaxFingers];
        private PlayerButtons toggled;

        public TouchControls(TouchLayout layout)
        {
            Layout = layout;
        }

        public TouchLayout Layout { get; set; }
        public Vector2 Move { get; private set; }
        public Vector2 LookDelta { get; private set; }
        public PlayerButtons Held { get; private set; }
        public bool StickActive { get; private set; }
        public Vector2 StickOrigin { get; private set; }

        public void Reset()
        {
            Array.Clear(fingers, 0, fingers.Length);
            toggled = PlayerButtons.None;
            Move = Vector2.zero;
            LookDelta = Vector2.zero;
            Held = PlayerButtons.None;
            StickActive = false;
        }

        public void Step(TouchPoint[] points, int count, float aspect)
        {
            Move = Vector2.zero;
            LookDelta = Vector2.zero;
            Held = PlayerButtons.None;
            StickActive = false;

            for (int i = 0; i < MaxFingers; i++)
            {
                fingers[i].Seen = false;
            }

            for (int i = 0; i < count; i++)
            {
                int slot = FindSlot(points[i].Id);
                if (slot >= 0)
                {
                    Track(ref fingers[slot], points[i], aspect);
                }
            }

            for (int i = 0; i < MaxFingers; i++)
            {
                if (!fingers[i].Seen)
                {
                    fingers[i].Down = false;
                }
            }

            Held |= toggled;
        }

        public static int ButtonAt(TouchLayout layout, Vector2 position, float aspect)
        {
            int best = -1;
            float bestDistance = 1f;
            for (int i = 0; i < layout.Buttons.Length; i++)
            {
                TouchButton b = layout.Buttons[i];
                Vector2 center = new Vector2(aspect - b.FromRight, b.FromTop);
                // Slightly larger than drawn: thumbs are not precise.
                float distance = (position - center).magnitude / (b.Radius * 1.15f);
                if (distance < bestDistance)
                {
                    bestDistance = distance;
                    best = i;
                }
            }

            return best;
        }

        /// <summary>Moves a button while keeping it fully on screen and off the stick area.</summary>
        public static void MoveButton(TouchLayout layout, int index, Vector2 position, float aspect)
        {
            TouchButton b = layout.Buttons[index];
            b.FromRight = Mathf.Clamp(aspect - position.x, b.Radius, aspect * 0.6f - b.Radius);
            b.FromTop = Mathf.Clamp(position.y, b.Radius, 1f - b.Radius);
        }

        private int FindSlot(int id)
        {
            int free = -1;
            for (int i = 0; i < MaxFingers; i++)
            {
                if (fingers[i].Down && fingers[i].Id == id)
                {
                    return i;
                }

                if (!fingers[i].Down && free < 0)
                {
                    free = i;
                }
            }

            return free;
        }

        private void Track(ref Finger f, TouchPoint point, float aspect)
        {
            if (!f.Down)
            {
                f = new Finger { Down = true, Id = point.Id, Origin = point.Position, Last = point.Position, Role = RoleFor(point.Position, aspect) };
                if (f.Role >= 0 && Layout.Buttons[f.Role].Toggle)
                {
                    toggled ^= Layout.Buttons[f.Role].Action;
                }
            }

            f.Seen = true;
            Vector2 delta = point.Position - f.Last;
            f.Last = point.Position;

            if (f.Role == Stick)
            {
                Vector2 push = (point.Position - f.Origin) * (1f / StickRadius);
                StickActive = true;
                StickOrigin = f.Origin;
                if (push.magnitude > SprintPush)
                {
                    Held |= PlayerButtons.Sprint;
                }

                push = Vector2.ClampMagnitude(push, 1f);
                Move = new Vector2(push.x, -push.y);
                return;
            }

            // A finger on a button also turns the view, so you can fire and track a target.
            LookDelta += new Vector2(delta.x, -delta.y);
            if (f.Role >= 0 && !Layout.Buttons[f.Role].Toggle)
            {
                Held |= Layout.Buttons[f.Role].Action;
            }
        }

        private int RoleFor(Vector2 position, float aspect)
        {
            int button = ButtonAt(Layout, position, aspect);
            if (button >= 0)
            {
                return button;
            }

            bool stickTaken = false;
            for (int i = 0; i < MaxFingers; i++)
            {
                stickTaken |= fingers[i].Down && fingers[i].Role == Stick;
            }

            return position.x < aspect * 0.4f && !stickTaken ? Stick : Look;
        }
    }
}
