using System.Collections.Generic;
using UnityEngine;

namespace CombatZone
{
    /// <summary>A straight cable between two points. The id must be unique in the scene.</summary>
    public class Zipline : MonoBehaviour
    {
        private static readonly List<Zipline> Active = new List<Zipline>();

        public int Id;
        public Transform StartPoint;
        public Transform EndPoint;

        // Unity can keep static data between two Play sessions, so clear it explicitly.
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        private static void ResetStatics()
        {
            Active.Clear();
        }

        private void OnEnable()
        {
            Active.Add(this);
        }

        private void OnDisable()
        {
            Active.Remove(this);
        }

        public static bool TryGet(int id, out Vector3 start, out Vector3 end)
        {
            for (int i = 0; i < Active.Count; i++)
            {
                if (Active[i].Id == id)
                {
                    start = Active[i].StartPoint.position;
                    end = Active[i].EndPoint.position;
                    return true;
                }
            }

            start = end = Vector3.zero;
            return false;
        }

        public static bool FindNearest(Vector3 point, float radius, out int id, out float distance)
        {
            id = -1;
            distance = 0f;
            float best = radius;

            for (int i = 0; i < Active.Count; i++)
            {
                Zipline zip = Active[i];
                float along = SegmentMath.Closest(zip.StartPoint.position, zip.EndPoint.position, point, out float gap);
                if (gap <= best)
                {
                    best = gap;
                    id = zip.Id;
                    distance = along;
                }
            }

            return id >= 0;
        }
    }
}
