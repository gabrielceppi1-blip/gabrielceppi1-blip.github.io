using System.Collections.Generic;
using UnityEngine;

namespace CombatZone.Essai
{
    /// <summary>
    /// Small world made of upright boxes, enough to test the movement rules without Unity physics.
    /// The player is a box here, and sloped boxes are ignored.
    /// </summary>
    public class BoxWorld : IMotorWorld
    {
        private const float Radius = 0.35f;
        private const float Gap = 0.001f;

        private List<Vector3> mins = new List<Vector3>();
        private List<Vector3> maxs = new List<Vector3>();
        private Dictionary<long, List<int>> cells = new Dictionary<long, List<int>>();
        private static readonly List<int> Empty = new List<int>();
        private float height = 1.8f;

        public bool HasZipline;
        public Vector3 ZipStart;
        public Vector3 ZipEnd;

        public Vector3 Position { get; private set; }

        public static BoxWorld FromLayout(bool match = false)
        {
            BoxWorld world = new BoxWorld
            {
                HasZipline = true,
                ZipStart = GreyboxLayout.ZiplineStart,
                ZipEnd = GreyboxLayout.ZiplineEnd
            };

            foreach (GreyboxBox box in GreyboxLayout.Boxes)
            {
                if (box.SlopeX == 0f)
                {
                    world.Add(box.Center, box.Size);
                }
            }

            if (match)
            {
                foreach (GreyboxBox box in GreyboxLayout.MatchBoxes)
                {
                    world.Add(box.Center, box.Size);
                }
            }

            return world;
        }

        public void Add(Vector3 center, Vector3 size)
        {
            mins.Add(center - size * 0.5f);
            maxs.Add(center + size * 0.5f);
            int index = mins.Count - 1;
            for (int x = Cell(mins[index].x - 1f); x <= Cell(maxs[index].x + 1f); x++)
            {
                for (int z = Cell(mins[index].z - 1f); z <= Cell(maxs[index].z + 1f); z++)
                {
                    if (!cells.TryGetValue(Key(x, z), out List<int> list))
                    {
                        cells[Key(x, z)] = list = new List<int>();
                    }

                    list.Add(index);
                }
            }
        }

        private static int Cell(float v)
        {
            return (int)System.Math.Floor(v / 25f);
        }

        private static long Key(int x, int z)
        {
            return x * 100000L + z;
        }

        private List<int> Near(int x, int z)
        {
            return cells.TryGetValue(Key(x, z), out List<int> list) ? list : Empty;
        }

        public void Teleport(Vector3 position)
        {
            Position = position;
        }

        public void SetHeight(float value)
        {
            height = value;
        }

        /// <summary>Same walls, another body.</summary>
        public BoxWorld Share()
        {
            return (BoxWorld)MemberwiseClone();
        }

        /// <summary>Part of the way (0 to 1) before the first wall.</summary>
        public float Cast(Vector3 from, Vector3 to)
        {
            // Only the boxes of the squares crossed by the ray, in order.
            Vector3 d = to - from;
            float length = Mathf.Max(0.001f, Mathf.Sqrt(d.x * d.x + d.z * d.z));
            int steps = (int)(length / 5f) + 1;
            float nearest = 1f;
            long done = long.MinValue;
            for (int s = 0; s <= steps && (float)(s - 6) / steps <= nearest; s++)
            {
                Vector3 p = from + d * ((float)s / steps);
                long key = Key(Cell(p.x), Cell(p.z));
                if (key == done || !cells.TryGetValue(key, out List<int> list))
                {
                    continue;
                }

                done = key;
                foreach (int i in list)
                {
                    float enter = 0f;
                    float exit = nearest;
                    for (int axis = 0; axis < 3 && enter <= exit; axis++)
                    {
                        float speed = Mathf.Abs(d[axis]) < 1e-6f ? 1e-6f : d[axis];
                        float a = (mins[i][axis] - from[axis]) / speed;
                        float b = (maxs[i][axis] - from[axis]) / speed;
                        enter = Mathf.Max(enter, Mathf.Min(a, b));
                        exit = Mathf.Min(exit, Mathf.Max(a, b));
                    }

                    nearest = enter <= exit ? enter : nearest;
                }
            }

            return nearest;
        }

        public bool Overlaps(Vector3 feet, float tall)
        {
            return Hit(feet, tall) >= 0;
        }

        /// <summary>True when a box stands between the two points.</summary>
        public bool Blocked(Vector3 from, Vector3 to)
        {
            for (int x = Cell(Mathf.Min(from.x, to.x)); x <= Cell(Mathf.Max(from.x, to.x)); x++)
            {
                for (int z = Cell(Mathf.Min(from.z, to.z)); z <= Cell(Mathf.Max(from.z, to.z)); z++)
                {
                    if (Blocked(from, to, Near(x, z)))
                    {
                        return true;
                    }
                }
            }

            return false;
        }

        private bool Blocked(Vector3 from, Vector3 to, List<int> candidates)
        {
            Vector3 d = to - from;
            foreach (int i in candidates)
            {
                float enter = 0f;
                float exit = 1f;
                for (int axis = 0; axis < 3 && enter <= exit; axis++)
                {
                    float speed = Mathf.Abs(d[axis]) < 1e-6f ? 1e-6f : d[axis];
                    float a = (mins[i][axis] - from[axis]) / speed;
                    float b = (maxs[i][axis] - from[axis]) / speed;
                    enter = Mathf.Max(enter, Mathf.Min(a, b));
                    exit = Mathf.Min(exit, Mathf.Max(a, b));
                }

                if (enter <= exit)
                {
                    return true;
                }
            }

            return false;
        }

        public MoveResult Move(Vector3 delta)
        {
            MoveResult result = new MoveResult();
            int steps = Mathf.Max(1, (int)(delta.magnitude / 0.1f) + 1);
            Vector3 part = delta / steps;

            for (int i = 0; i < steps; i++)
            {
                result.Sides |= MoveAxis(0, part.x);
                result.Sides |= MoveAxis(2, part.z);
                if (MoveAxis(1, part.y))
                {
                    result.Below |= part.y < 0f;
                    result.Above |= part.y > 0f;
                }
            }

            return result;
        }

        public bool HasHeadroom(float tall)
        {
            return Hit(Position, tall) < 0;
        }

        public bool ProbeGround(out Vector3 normal)
        {
            normal = Vector3.up;
            return Hit(Position - Vector3.up * 0.1f, 0.05f) >= 0;
        }

        public bool FindLedge(Vector3 forward, float minHeight, float maxHeight, float standHeight, out Vector3 standPoint)
        {
            standPoint = Vector3.zero;
            Vector3 low = Position + Vector3.up * (minHeight * 0.9f);

            for (float reach = 0f; reach <= Radius + 0.45f; reach += 0.02f)
            {
                Vector3 p = low + forward * reach;
                foreach (int i in Near(Cell(p.x), Cell(p.z)))
                {
                    if (!Inside(p, i))
                    {
                        continue;
                    }

                    standPoint = p + forward * (Radius + 0.05f);
                    standPoint.y = maxs[i].y + 0.03f;
                    float rise = standPoint.y - Position.y;
                    return rise >= minHeight && rise <= maxHeight + 0.1f
                        && Hit(standPoint, standHeight) < 0
                        && Hit(Position + Vector3.up * 0.05f, rise + standHeight - 0.05f) < 0;
                }
            }

            return false;
        }

        public bool FindZipline(Vector3 point, float radius, out int id, out float distance)
        {
            id = 1;
            distance = SegmentMath.Closest(ZipStart, ZipEnd, point, out float gap);
            return HasZipline && gap <= radius;
        }

        public bool GetZipline(int id, out Vector3 start, out Vector3 end)
        {
            start = ZipStart;
            end = ZipEnd;
            return HasZipline;
        }

        private bool MoveAxis(int axis, float amount)
        {
            Vector3 p = Position;
            p[axis] += amount;
            int box = Hit(p, height);
            if (box < 0)
            {
                Position = p;
                return false;
            }

            if (axis == 1)
            {
                p.y = amount < 0f ? maxs[box].y + Gap : mins[box].y - height - Gap;
            }
            else
            {
                p[axis] = amount > 0f ? mins[box][axis] - Radius - Gap : maxs[box][axis] + Radius + Gap;
            }

            if (Hit(p, height) < 0)
            {
                Position = p;
            }

            return true;
        }

        private int Hit(Vector3 feet, float tall)
        {
            foreach (int i in Near(Cell(feet.x), Cell(feet.z)))
            {
                if (feet.x + Radius > mins[i].x && feet.x - Radius < maxs[i].x
                    && feet.z + Radius > mins[i].z && feet.z - Radius < maxs[i].z
                    && feet.y + tall > mins[i].y && feet.y < maxs[i].y)
                {
                    return i;
                }
            }

            return -1;
        }

        private bool Inside(Vector3 p, int i)
        {
            return p.x > mins[i].x && p.x < maxs[i].x && p.y > mins[i].y && p.y < maxs[i].y
                && p.z > mins[i].z && p.z < maxs[i].z;
        }
    }
}
