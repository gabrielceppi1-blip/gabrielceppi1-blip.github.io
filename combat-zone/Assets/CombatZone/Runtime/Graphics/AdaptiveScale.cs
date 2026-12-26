using UnityEngine;

namespace CombatZone
{
    /// <summary>
    /// Lowers the 3D resolution when frames take too long, and raises it slowly when there is
    /// room again. The interface always stays sharp.
    /// </summary>
    public class AdaptiveScale
    {
        private const float Window = 0.5f;
        private const float Step = 0.05f;
        private const int CalmWindowsBeforeRaise = 6;

        private readonly float min;
        private readonly float max;
        private readonly float targetFrame;
        private float time;
        private int frames;
        private int calm;

        public AdaptiveScale(float min, float max, float targetFps)
        {
            this.min = min;
            this.max = max;
            targetFrame = 1f / targetFps;
            Scale = max;
        }

        public float Scale { get; private set; }

        /// <returns>True when the scale changed.</returns>
        public bool AddFrame(float duration)
        {
            time += duration;
            frames++;
            if (time < Window)
            {
                return false;
            }

            float average = time / frames;
            time = 0f;
            frames = 0;
            float before = Scale;

            if (average > targetFrame * 1.08f)
            {
                calm = 0;
                Scale = Mathf.Max(min, Scale - Step * (average > targetFrame * 1.4f ? 3f : 1f));
            }
            else if (++calm >= CalmWindowsBeforeRaise)
            {
                calm = 0;
                Scale = Mathf.Min(max, Scale + Step);
            }

            return Scale != before;
        }
    }
}
