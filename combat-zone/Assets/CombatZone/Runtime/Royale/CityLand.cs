using System;
using System.Collections.Generic;
using UnityEngine;

namespace CombatZone
{
    /// <summary>A place and a direction. Boxes are upright and straight inside their frame.</summary>
    public struct CityFrame
    {
        public float X;
        public float Z;
        public float Cos;
        public float Sin;

        public CityFrame(float x, float z, float degrees)
        {
            X = x;
            Z = z;
            Cos = Mathf.Cos(degrees * Mathf.Deg2Rad);
            Sin = Mathf.Sin(degrees * Mathf.Deg2Rad);
        }

        // Turning by the angle brings +z towards +x, like a view that turns right.
        public Vector3 ToWorld(Vector3 p)
        {
            return new Vector3(X + p.x * Cos + p.z * Sin, p.y, Z - p.x * Sin + p.z * Cos);
        }

        public Vector3 ToLocal(Vector3 p)
        {
            float x = p.x - X;
            float z = p.z - Z;
            return new Vector3(x * Cos - z * Sin, p.y, x * Sin + z * Cos);
        }
    }

    public class CityRoad
    {
        public float Width;
        public bool Dirt;
        public readonly List<Vector3> Points = new List<Vector3>();
    }

    /// <summary>The ground of the island: hills, coast, flat areas for the buildings and roads.</summary>
    public class CityLand
    {
        public const float Step = 4f;
        public const float Edge = 520f;
        public const int Side = 261;
        public const float FarGround = -80f;

        public readonly float[] Heights = new float[Side * Side];
        public readonly List<CityRoad> Roads = new List<CityRoad>();
        private float highest = 60f;

        public CityLand()
        {
            for (int i = 0; i < Side; i++)
            {
                for (int j = 0; j < Side; j++)
                {
                    Heights[i * Side + j] = Natural(-Edge + i * Step, -Edge + j * Step);
                }
            }
        }

        private static float Hash(int x, int z)
        {
            unchecked
            {
                uint h = (uint)(x * 374761393 + z * 668265263);
                h = (h ^ (h >> 13)) * 1274126177;
                return ((h ^ (h >> 16)) & 0xffff) / 65535f;
            }
        }

        /// <summary>Smooth noise from 0 to 1.</summary>
        public static float Noise(float x, float z)
        {
            int i = (int)Math.Floor(x);
            int j = (int)Math.Floor(z);
            float u = x - i;
            float v = z - j;
            u = u * u * (3f - 2f * u);
            v = v * v * (3f - 2f * v);
            return Mathf.Lerp(Mathf.Lerp(Hash(i, j), Hash(i + 1, j), u), Mathf.Lerp(Hash(i, j + 1), Hash(i + 1, j + 1), u), v);
        }

        private static float Bump(float x, float z, float cx, float cz, float radius, float high)
        {
            float d = ((x - cx) * (x - cx) + (z - cz) * (z - cz)) / (radius * radius);
            return high * Mathf.Exp(-d * 1.6f);
        }

        /// <summary>Distance to the sea, in metres; negative in the water. The coast runs along the south and the east.</summary>
        public static float Coast(float x, float z)
        {
            float wobble = (Noise(x / 90f + 7f, z / 90f) - 0.5f) * 70f + (Noise(x / 34f, z / 34f + 3f) - 0.5f) * 20f;
            // The cape of the lighthouse, at the south-west.
            float cape = Bump(x, z, -330f, -400f, 95f, 90f);
            // The harbour is a bay.
            float bay = Bump(x, z, 190f, -410f, 170f, 95f);
            float south = z + 372f + wobble + cape - bay;
            float east = 465f - x + wobble - Bump(x, z, 460f, -330f, 170f, 110f);
            return Mathf.Min(south, east);
        }

        private static float Natural(float x, float z)
        {
            float hills = (Noise(x / 170f + 20f, z / 170f + 5f) - 0.42f) * 30f + (Noise(x / 62f, z / 62f) - 0.5f) * 9f + (Noise(x / 23f + 9f, z / 23f) - 0.5f) * 2.4f;
            float h = 11f + hills
                + Bump(x, z, -265f, 235f, 170f, 34f)
                + Bump(x, z, 40f, 440f, 210f, 26f)
                + Bump(x, z, -470f, 20f, 130f, 34f)
                + Bump(x, z, 330f, 300f, 140f, 20f);
            float coast = Coast(x, z);
            float shore = Mathf.Clamp01(coast / 85f);
            shore = shore * shore * (3f - 2f * shore);
            float land = Mathf.Lerp(0.4f, Mathf.Max(2.6f, h), shore);
            return coast > 0f ? land : Mathf.Max(-7f, 0.4f + coast * 0.11f);
        }

        /// <summary>The country around the island that can be played: only a picture, mountains far away.</summary>
        public static float Beyond(float x, float z)
        {
            float away = Mathf.Max(0f, Mathf.Max(Mathf.Abs(x), Mathf.Abs(z)) - Edge);
            float shore = Mathf.Clamp01(Coast(x, z) / 200f);
            return Natural(x, z) + shore * Mathf.Min(1f, away / 900f) * (60f + 190f * Noise(x / 310f, z / 310f) + 60f * Noise(x / 90f, z / 90f));
        }

        public float Height(float x, float z)
        {
            float u = (x + Edge) / Step;
            float v = (z + Edge) / Step;
            if (u < 0f || v < 0f || u >= Side - 1 || v >= Side - 1)
            {
                // The duel arenas are far away, below everything.
                return FarGround;
            }

            int i = (int)u;
            int j = (int)v;
            u -= i;
            v -= j;
            int k = i * Side + j;
            // The same two triangles as the picture.
            float a = Heights[k];
            float b = Heights[k + Side + 1];
            return u > v
                ? a + (Heights[k + Side] - a) * u + (b - Heights[k + Side]) * v
                : a + (Heights[k + 1] - a) * v + (b - Heights[k + 1]) * u;
        }

        public Vector3 Normal(float x, float z)
        {
            return new Vector3(Height(x - 1f, z) - Height(x + 1f, z), 2f, Height(x, z - 1f) - Height(x, z + 1f)).normalized;
        }

        public float Cast(Vector3 from, Vector3 to)
        {
            if (Mathf.Min(from.y, to.y) > highest)
            {
                return 1f;
            }

            Vector3 d = to - from;
            float flat = Mathf.Sqrt(d.x * d.x + d.z * d.z);
            if (flat < 0.01f)
            {
                float ground = Height(from.x, from.z);
                return to.y >= ground ? 1f : from.y <= ground ? 0f : (from.y - ground) / (from.y - to.y);
            }

            int steps = Mathf.Max(1, (int)(flat / 3f));
            float before = 0f;
            for (int i = 1; i <= steps; i++)
            {
                float at = (float)i / steps;
                if (from.y + d.y * at < Height(from.x + d.x * at, from.z + d.z * at))
                {
                    for (int k = 0; k < 7; k++)
                    {
                        float mid = (before + at) * 0.5f;
                        if (from.y + d.y * mid < Height(from.x + d.x * mid, from.z + d.z * mid))
                        {
                            at = mid;
                        }
                        else
                        {
                            before = mid;
                        }
                    }

                    return at;
                }

                before = at;
            }

            return 1f;
        }

        /// <summary>Makes a rectangle flat, with gentle edges. Returns its height.</summary>
        public float Flatten(CityFrame frame, float halfX, float halfZ, float blend, float height)
        {
            float reach = Mathf.Sqrt(halfX * halfX + halfZ * halfZ) + blend;
            Each(frame.X, frame.Z, reach, (k, x, z) =>
            {
                Vector3 p = frame.ToLocal(new Vector3(x, 0f, z));
                float dx = Mathf.Max(0f, Mathf.Abs(p.x) - halfX);
                float dz = Mathf.Max(0f, Mathf.Abs(p.z) - halfZ);
                float t = Mathf.Clamp01(1f - Mathf.Sqrt(dx * dx + dz * dz) / blend);
                Heights[k] = Mathf.Lerp(Heights[k], height, t * t * (3f - 2f * t));
            });
            return height;
        }

        private void Each(float x, float z, float reach, Action<int, float, float> act)
        {
            int i1 = Mathf.Min(Side - 1, (int)((x + reach + Edge) / Step));
            int j1 = Mathf.Min(Side - 1, (int)((z + reach + Edge) / Step));
            for (int i = Mathf.Max(0, (int)((x - reach + Edge) / Step)); i <= i1; i++)
            {
                for (int j = Mathf.Max(0, (int)((z - reach + Edge) / Step)); j <= j1; j++)
                {
                    act(i * Side + j, -Edge + i * Step, -Edge + j * Step);
                }
            }
        }

        /// <summary>A road through a few points: soft curves, gentle slopes, and the ground follows it.</summary>
        /// <param name="points">x, z, x, z...</param>
        public CityRoad Road(float width, bool dirt, params float[] points)
        {
            CityRoad road = new CityRoad { Width = width, Dirt = dirt };
            int n = points.Length / 2;
            for (int i = 0; i < n - 1; i++)
            {
                Vector3 a = Pick(points, i - 1);
                Vector3 b = Pick(points, i);
                Vector3 c = Pick(points, i + 1);
                Vector3 d = Pick(points, i + 2);
                int parts = Mathf.Max(1, (int)((c - b).magnitude / 6f));
                for (int k = 0; k < parts + (i == n - 2 ? 1 : 0); k++)
                {
                    float t = (float)k / parts;
                    Vector3 p = (b * 2f + (c - a) * t + (a * 2f - b * 5f + c * 4f - d) * (t * t) + (b * 3f - a - c * 3f + d) * (t * t * t)) * 0.5f;
                    p.y = Mathf.Max(1.4f, Height(p.x, p.z));
                    road.Points.Add(p);
                }
            }

            for (int pass = 0; pass < 14; pass++)
            {
                for (int i = 1; i < road.Points.Count - 1; i++)
                {
                    Vector3 p = road.Points[i];
                    p.y = (road.Points[i - 1].y + p.y * 2f + road.Points[i + 1].y) * 0.25f;
                    road.Points[i] = p;
                }
            }

            Dictionary<int, float> near = new Dictionary<int, float>();
            Dictionary<int, float> wanted = new Dictionary<int, float>();
            float half = width * 0.5f + 2.2f;
            for (int s = 0; s < road.Points.Count - 1; s++)
            {
                Vector3 a = road.Points[s];
                Vector3 ab = road.Points[s + 1] - a;
                float length = ab.x * ab.x + ab.z * ab.z;
                Each(a.x + ab.x * 0.5f, a.z + ab.z * 0.5f, half + 14f, (k, x, z) =>
                {
                    float t = Mathf.Clamp01(((x - a.x) * ab.x + (z - a.z) * ab.z) / length);
                    float dx = x - a.x - ab.x * t;
                    float dz = z - a.z - ab.z * t;
                    float distance = Mathf.Sqrt(dx * dx + dz * dz);
                    if (!near.TryGetValue(k, out float old) || distance < old)
                    {
                        near[k] = distance;
                        wanted[k] = a.y + ab.y * t;
                    }
                });
            }

            foreach (KeyValuePair<int, float> pair in near)
            {
                float t = Mathf.Clamp01(1f - (pair.Value - half) / 9f);
                Heights[pair.Key] = Mathf.Lerp(Heights[pair.Key], wanted[pair.Key], t * t * (3f - 2f * t));
            }

            Roads.Add(road);
            return road;
        }

        private static Vector3 Pick(float[] points, int i)
        {
            i = Mathf.Max(0, Mathf.Min(points.Length / 2 - 1, i));
            return new Vector3(points[i * 2], 0f, points[i * 2 + 1]);
        }

        /// <summary>Distance to the edge of the nearest road.</summary>
        public float FromRoad(float x, float z)
        {
            float best = 1000f;
            foreach (CityRoad road in Roads)
            {
                for (int i = 0; i < road.Points.Count - 1; i++)
                {
                    Vector3 a = road.Points[i];
                    if (Mathf.Abs(a.x - x) > 40f || Mathf.Abs(a.z - z) > 40f)
                    {
                        continue;
                    }

                    Vector3 ab = road.Points[i + 1] - a;
                    float t = Mathf.Clamp01(((x - a.x) * ab.x + (z - a.z) * ab.z) / (ab.x * ab.x + ab.z * ab.z));
                    float dx = x - a.x - ab.x * t;
                    float dz = z - a.z - ab.z * t;
                    best = Mathf.Min(best, Mathf.Sqrt(dx * dx + dz * dz) - road.Width * 0.5f);
                }
            }

            return best;
        }

        public void Finish()
        {
            highest = 0f;
            foreach (float h in Heights)
            {
                highest = Mathf.Max(highest, h);
            }
        }
    }
}
