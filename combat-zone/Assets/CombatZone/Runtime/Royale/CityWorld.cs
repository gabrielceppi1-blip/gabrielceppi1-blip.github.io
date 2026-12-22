using System;
using System.Collections.Generic;
using UnityEngine;

namespace CombatZone
{
    /// <summary>
    /// Collisions of the island: hilly ground and upright boxes, turned any way, sorted in 4 m
    /// squares. One instance per player; they all share the same boxes. Low obstacles (stairs,
    /// kerbs, gentle slopes) are walked up.
    /// </summary>
    public class CityWorld : IMotorWorld
    {
        public const float Radius = 0.35f;
        private const float Cell = 4f;
        private const float Gap = 0.001f;
        private const float StepUp = 0.36f;

        private readonly CityLand land;
        private readonly CityFrame[] frames;
        private readonly int[] frameOf;
        private Vector3[] mins;
        private Vector3[] maxs;
        private int[] starts;
        private int[] items;
        private float originX;
        private float originZ;
        private int width;
        private int depth;
        private float height = 1.8f;

        public Vector3 Position { get; private set; }

        public CityWorld(CityLand land, List<CityFrame> places, List<CityBox> boxes, float minX, float maxX, float minZ, float maxZ)
        {
            this.land = land;
            frames = places.ToArray();
            frameOf = new int[boxes.Count];
            originX = minX;
            originZ = minZ;
            width = (int)((maxX - minX) / Cell) + 1;
            depth = (int)((maxZ - minZ) / Cell) + 1;
            mins = new Vector3[boxes.Count];
            maxs = new Vector3[boxes.Count];
            int[] counts = new int[width * depth + 1];
            for (int i = 0; i < boxes.Count; i++)
            {
                mins[i] = boxes[i].Min;
                maxs[i] = boxes[i].Max;
                frameOf[i] = boxes[i].Frame;
            }

            Visit((cell, i) => counts[cell + 1]++);
            for (int i = 1; i < counts.Length; i++)
            {
                counts[i] += counts[i - 1];
            }

            starts = (int[])counts.Clone();
            items = new int[counts[counts.Length - 1]];
            Visit((cell, i) => items[counts[cell]++] = i);
        }

        private void Visit(Action<int, int> each)
        {
            const float Pad = Radius + 0.05f;
            for (int i = 0; i < mins.Length; i++)
            {
                Vector3 c = frames[frameOf[i]].ToWorld((mins[i] + maxs[i]) * 0.5f);
                Vector3 half = (maxs[i] - mins[i]) * 0.5f;
                float cos = Mathf.Abs(frames[frameOf[i]].Cos);
                float sin = Mathf.Abs(frames[frameOf[i]].Sin);
                float hx = half.x * cos + half.z * sin + Pad;
                float hz = half.x * sin + half.z * cos + Pad;
                int x1 = Column(c.x + hx);
                int z1 = Row(c.z + hz);
                for (int x = Column(c.x - hx); x <= x1; x++)
                {
                    for (int z = Row(c.z - hz); z <= z1; z++)
                    {
                        each(x * depth + z, i);
                    }
                }
            }
        }

        private int Column(float x)
        {
            return Mathf.Max(0, Mathf.Min(width - 1, (int)((x - originX) / Cell)));
        }

        private int Row(float z)
        {
            return Mathf.Max(0, Mathf.Min(depth - 1, (int)((z - originZ) / Cell)));
        }

        /// <summary>Same walls, another body.</summary>
        public CityWorld Share()
        {
            return (CityWorld)MemberwiseClone();
        }

        public void Teleport(Vector3 position)
        {
            Position = position;
        }

        public void SetHeight(float value)
        {
            height = value;
        }

        /// <summary>Part of the way (0 to 1) before the first wall or the ground.</summary>
        public float Cast(Vector3 from, Vector3 to)
        {
            Vector3 d = to - from;
            float nearest = land.Cast(from, to);
            float length = Mathf.Sqrt(d.x * d.x + d.z * d.z);
            float dx = Safe(d.x);
            float dy = Safe(d.y);
            float dz = Safe(d.z);
            int x = Column(from.x);
            int z = Row(from.z);
            int stepX = dx > 0f ? 1 : -1;
            int stepZ = dz > 0f ? 1 : -1;
            float nextX = (originX + (x + (stepX > 0 ? 1 : 0)) * Cell - from.x) / dx;
            float nextZ = (originZ + (z + (stepZ > 0 ? 1 : 0)) * Cell - from.z) / dz;
            float perX = Cell / Mathf.Abs(dx);
            float perZ = Cell / Mathf.Abs(dz);
            float at = 0f;
            int guard = (int)(length / Cell) * 2 + 4;
            while (at <= nearest && guard-- > 0)
            {
                int cell = x * depth + z;
                for (int k = starts[cell]; k < starts[cell + 1]; k++)
                {
                    int i = items[k];
                    float a = (mins[i].y - from.y) / dy;
                    float b = (maxs[i].y - from.y) / dy;
                    float enter = Mathf.Max(0f, Mathf.Min(a, b));
                    float exit = Mathf.Min(nearest, Mathf.Max(a, b));
                    if (enter > exit)
                    {
                        continue;
                    }

                    CityFrame f = frames[frameOf[i]];
                    float px = from.x - f.X;
                    float pz = from.z - f.Z;
                    float fx = px * f.Cos - pz * f.Sin;
                    float fz = px * f.Sin + pz * f.Cos;
                    float gx = Safe(d.x * f.Cos - d.z * f.Sin);
                    float gz = Safe(d.x * f.Sin + d.z * f.Cos);
                    a = (mins[i].x - fx) / gx;
                    b = (maxs[i].x - fx) / gx;
                    enter = Mathf.Max(enter, Mathf.Min(a, b));
                    exit = Mathf.Min(exit, Mathf.Max(a, b));
                    a = (mins[i].z - fz) / gz;
                    b = (maxs[i].z - fz) / gz;
                    enter = Mathf.Max(enter, Mathf.Min(a, b));
                    exit = Mathf.Min(exit, Mathf.Max(a, b));
                    nearest = enter <= exit ? enter : nearest;
                }

                if (nextX < nextZ)
                {
                    at = nextX;
                    nextX += perX;
                    x += stepX;
                }
                else
                {
                    at = nextZ;
                    nextZ += perZ;
                    z += stepZ;
                }

                if (x < 0 || z < 0 || x >= width || z >= depth)
                {
                    break;
                }
            }

            return nearest;
        }

        private static float Safe(float v)
        {
            return Mathf.Abs(v) < 1e-6f ? 1e-6f : v;
        }

        public bool Blocked(Vector3 from, Vector3 to)
        {
            return Cast(from, to) < 0.999f;
        }

        public bool Overlaps(Vector3 feet, float tall)
        {
            return Hit(feet, tall) != Free;
        }

        /// <summary>Height of the first floor under a point.</summary>
        public float FloorUnder(Vector3 p)
        {
            Vector3 low = new Vector3(p.x, land.Height(p.x, p.z) - 0.5f, p.z);
            return p.y - Cast(p, low) * (p.y - low.y);
        }

        public MoveResult Move(Vector3 delta)
        {
            MoveResult result = new MoveResult();
            int steps = Mathf.Max(1, (int)(delta.magnitude / 0.25f) + 1);
            Vector3 part = delta / steps;
            for (int i = 0; i < steps; i++)
            {
                result.Sides |= (part.x != 0f || part.z != 0f) && MoveFlat(part.x, part.z);
                if (MoveUp(part.y))
                {
                    result.Below |= part.y < 0f;
                    result.Above |= part.y > 0f;
                }
            }

            return result;
        }

        public bool HasHeadroom(float tall)
        {
            return Hit(Position, tall) == Free;
        }

        public bool ProbeGround(out Vector3 normal)
        {
            normal = Position.y < land.Height(Position.x, Position.z) + 0.15f ? land.Normal(Position.x, Position.z) : Vector3.up;
            return Hit(Position - Vector3.up * 0.1f, 0.05f) != Free;
        }

        public bool FindLedge(Vector3 forward, float minHeight, float maxHeight, float standHeight, out Vector3 standPoint)
        {
            standPoint = Vector3.zero;
            Vector3 low = Position + Vector3.up * (minHeight * 0.9f);
            for (float reach = 0.3f; reach <= Radius + 0.45f; reach += 0.05f)
            {
                Vector3 p = low + forward * reach;
                int cell = Column(p.x) * depth + Row(p.z);
                for (int k = starts[cell]; k < starts[cell + 1]; k++)
                {
                    int i = items[k];
                    Vector3 q = frames[frameOf[i]].ToLocal(p);
                    if (q.x <= mins[i].x || q.x >= maxs[i].x || q.y <= mins[i].y || q.y >= maxs[i].y || q.z <= mins[i].z || q.z >= maxs[i].z)
                    {
                        continue;
                    }

                    standPoint = p + forward * (Radius + 0.05f);
                    standPoint.y = maxs[i].y + 0.03f;
                    float rise = standPoint.y - Position.y;
                    return rise >= minHeight && rise <= maxHeight + 0.1f
                        && Hit(standPoint, standHeight) == Free
                        && Hit(Position + Vector3.up * 0.05f, rise + standHeight - 0.05f) == Free;
                }
            }

            return false;
        }

        public bool FindZipline(Vector3 point, float radius, out int id, out float distance)
        {
            id = -1;
            distance = 0f;
            return false;
        }

        public bool GetZipline(int id, out Vector3 start, out Vector3 end)
        {
            start = end = Vector3.zero;
            return false;
        }

        private bool MoveUp(float amount)
        {
            Vector3 p = Position;
            p.y += amount;
            int box = Hit(p, height);
            if (box == Free)
            {
                Position = p;
                return false;
            }

            p.y = box == Ground ? land.Height(p.x, p.z) + Gap : amount < 0f ? maxs[box].y + Gap : mins[box].y - height - Gap;
            if (Hit(p, height) == Free)
            {
                Position = p;
            }

            return true;
        }

        /// <summary>One short step sideways: walks up low things, slides along the others.</summary>
        private bool MoveFlat(float x, float z)
        {
            Vector3 p = Position;
            p.x += x;
            p.z += z;
            bool touched = false;
            for (int turn = 0; turn < 4; turn++)
            {
                int box = Hit(p, height);
                if (box == Free)
                {
                    Position = p;
                    return touched;
                }

                Vector3 up = p;
                up.y = (box == Ground ? land.Height(p.x, p.z) : maxs[box].y) + Gap;
                if (up.y - Position.y <= StepUp && Hit(up, height) == Free)
                {
                    Position = up;
                    return touched;
                }

                touched = true;
                if (box == Ground)
                {
                    // Under a floor or on a cliff: stay here.
                    return true;
                }

                // Out by the nearest side of the box.
                CityFrame f = frames[frameOf[box]];
                Vector3 q = f.ToLocal(p);
                float left = q.x + Radius - mins[box].x;
                float right = maxs[box].x - q.x + Radius;
                float front = q.z + Radius - mins[box].z;
                float back = maxs[box].z - q.z + Radius;
                float least = Mathf.Min(Mathf.Min(left, right), Mathf.Min(front, back)) + Gap;
                if (left + Gap <= least)
                {
                    q.x -= least;
                }
                else if (right + Gap <= least)
                {
                    q.x += least;
                }
                else if (front + Gap <= least)
                {
                    q.z -= least;
                }
                else
                {
                    q.z += least;
                }

                p = f.ToWorld(q);
            }

            return true;
        }

        private const int Free = -1;
        private const int Ground = -2;

        private int Hit(Vector3 feet, float tall)
        {
            int cell = Column(feet.x) * depth + Row(feet.z);
            float top = feet.y + tall;
            int found = Free;
            for (int k = starts[cell]; k < starts[cell + 1]; k++)
            {
                int i = items[k];
                // The highest one: on stairs, the next step decides whether we can walk up.
                if (top <= mins[i].y || feet.y >= maxs[i].y || (found >= 0 && maxs[i].y <= maxs[found].y))
                {
                    continue;
                }

                CityFrame f = frames[frameOf[i]];
                float px = feet.x - f.X;
                float pz = feet.z - f.Z;
                float x = px * f.Cos - pz * f.Sin;
                float z = px * f.Sin + pz * f.Cos;
                if (x + Radius > mins[i].x && x - Radius < maxs[i].x && z + Radius > mins[i].z && z - Radius < maxs[i].z)
                {
                    found = i;
                }
            }

            return found == Free && feet.y < land.Height(feet.x, feet.z) ? Ground : found;
        }
    }
}
