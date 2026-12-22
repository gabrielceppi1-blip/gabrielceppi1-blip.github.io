using System;
using UnityEngine;

namespace CombatZone
{
    [Flags]
    public enum PlayerButtons
    {
        None = 0,
        Jump = 1 << 0,
        Sprint = 1 << 1,
        Slide = 1 << 2,
        Use = 1 << 3,
        Fire = 1 << 4,
        Aim = 1 << 5,
        Reload = 1 << 6,
        Heal = 1 << 7,
        Gadget = 1 << 8,
        Swap = 1 << 9
    }

    /// <summary>
    /// Everything the player asks for during one simulation tick.
    /// Online (step 4), this is the only thing the client sends to the server.
    /// </summary>
    public struct PlayerCommand
    {
        public int Tick;
        public Vector2 Move;
        public float Yaw;
        public float Pitch;
        public PlayerButtons Buttons;

        public bool Has(PlayerButtons button)
        {
            return (Buttons & button) != 0;
        }
    }
}
