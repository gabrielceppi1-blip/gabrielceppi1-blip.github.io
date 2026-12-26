using UnityEngine;

namespace CombatZone
{
    public static class SegmentMath
    {
        /// <summary>Distance along a-b of the point closest to p; gap is how far p is from it.</summary>
        public static float Closest(Vector3 a, Vector3 b, Vector3 p, out float gap)
        {
            Vector3 ab = b - a;
            float length = ab.magnitude;
            Vector3 along = ab / length;
            float distance = Mathf.Clamp(Vector3.Dot(p - a, along), 0f, length);
            gap = (a + along * distance - p).magnitude;
            return distance;
        }
    }
}
