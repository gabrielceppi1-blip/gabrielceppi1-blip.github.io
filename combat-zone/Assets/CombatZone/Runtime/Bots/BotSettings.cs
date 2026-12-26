using System;

namespace CombatZone
{
    /// <summary>Bot tuning. Angles in degrees, distances in metres, times in seconds.</summary>
    [Serializable]
    public class BotSettings
    {
        public float ReactionTime = 0.4f;
        public float TurnSpeed = 260f;
        // Aim error when a target appears, and after SettleTime seconds of tracking it.
        public float StartError = 6f;
        public float SettledError = 1.8f;
        public float SettleTime = 1.5f;
        public float RecoilControl = 0.6f;
        public float BurstTime = 0.45f;
        public float PauseTime = 0.35f;
        public float ViewDistance = 55f;
        public float ViewAngle = 110f;
        public float MemoryTime = 4f;

        public static BotSettings Easy()
        {
            return new BotSettings
            {
                ReactionTime = 0.7f, TurnSpeed = 180f, StartError = 9f, SettledError = 3.2f,
                SettleTime = 2.2f, RecoilControl = 0.3f, BurstTime = 0.3f, PauseTime = 0.6f
            };
        }

        public static BotSettings Hard()
        {
            return new BotSettings
            {
                ReactionTime = 0.25f, TurnSpeed = 360f, StartError = 4f, SettledError = 1f,
                SettleTime = 1f, RecoilControl = 0.85f, BurstTime = 0.6f, PauseTime = 0.25f
            };
        }
    }
}
