using System;
using UnityEngine;

namespace CombatZone
{
    [Serializable]
    public class StormSettings
    {
        // Each circle is announced this long before the storm starts to move towards it.
        public float WarningTime = 60f;
        public float[] Radii = { 520f, 300f, 170f, 100f, 60f };
        public float[] ShrinkTimes = { 110f, 100f, 90f, 80f, 70f };
        public float[] DamagePerSecond = { 1f, 2f, 3f, 5f, 8f, 10f };
    }

    public struct StormCircle
    {
        public Vector3 Center;
        public float Radius;

        public bool Contains(Vector3 point)
        {
            return SignalMap.Flat(point - Center) <= Radius;
        }
    }

    /// <summary>
    /// The sandstorm. The whole route is drawn from the seed, so the state at any time is a
    /// simple lookup: every machine finds the same circle without extra messages.
    /// </summary>
    public class Storm
    {
        private readonly StormSettings settings;
        private readonly StormCircle[] circles;

        public Storm(StormSettings settings, int seed)
        {
            this.settings = settings;
            System.Random random = new System.Random(seed);
            circles = new StormCircle[settings.Radii.Length + 1];
            circles[0] = new StormCircle { Center = Vector3.zero, Radius = SignalMap.HalfSize * 1.45f };

            for (int i = 1; i < circles.Length; i++)
            {
                StormCircle from = circles[i - 1];
                float radius = settings.Radii[i - 1];
                bool last = i == circles.Length - 1;

                // The zone shrinks and moves. The last one even leaves the previous circle a little.
                float room = last ? from.Radius : from.Radius - radius;
                float shift = room * (0.5f + 0.5f * (float)random.NextDouble());
                float angle = (float)random.NextDouble() * Mathf.PI * 2f;
                float limit = SignalMap.HalfSize - Mathf.Min(radius, 250f);
                Vector3 center = from.Center + new Vector3(Mathf.Cos(angle), 0f, Mathf.Sin(angle)) * (i == 1 ? shift * 0.6f : shift);
                center.x = Mathf.Clamp(center.x, -limit, limit);
                center.z = Mathf.Clamp(center.z, -limit, limit);

                if (last)
                {
                    // The final antenna stands on a crossroads.
                    center.x = Mathf.Round(center.x / SignalMap.Grid) * SignalMap.Grid;
                    center.z = Mathf.Round(center.z / SignalMap.Grid) * SignalMap.Grid;
                }

                circles[i] = new StormCircle { Center = center, Radius = radius };
            }

            foreach (float time in settings.ShrinkTimes)
            {
                EndTime += settings.WarningTime + time;
            }
        }

        /// <summary>When the last circle is reached and the final antenna lights up.</summary>
        public float EndTime { get; private set; }

        public Vector3 FinalPoint
        {
            get { return circles[circles.Length - 1].Center; }
        }

        /// <param name="wait">Seconds before the storm moves; 0 while it is moving.</param>
        public StormCircle At(float time, out StormCircle next, out float wait, out float damage)
        {
            for (int i = 0; i < settings.ShrinkTimes.Length; i++)
            {
                next = circles[i + 1];
                damage = settings.DamagePerSecond[i];
                if (time < settings.WarningTime)
                {
                    wait = settings.WarningTime - time;
                    return circles[i];
                }

                time -= settings.WarningTime;
                if (time < settings.ShrinkTimes[i])
                {
                    wait = 0f;
                    float t = time / settings.ShrinkTimes[i];
                    return new StormCircle
                    {
                        Center = Vector3.Lerp(circles[i].Center, next.Center, t),
                        Radius = Mathf.Lerp(circles[i].Radius, next.Radius, t)
                    };
                }

                time -= settings.ShrinkTimes[i];
            }

            next = circles[circles.Length - 1];
            wait = 0f;
            damage = settings.DamagePerSecond[settings.DamagePerSecond.Length - 1];
            return next;
        }
    }
}
