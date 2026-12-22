using System.Collections.Generic;
using UnityEngine;

namespace CombatZone
{
    public struct District
    {
        public string Name;
        public Vector3 Center;
        public float Radius;

        public District(string name, float x, float z, float radius)
        {
            Name = name;
            Center = new Vector3(x, 0f, z);
            Radius = radius;
        }
    }

    /// <summary>
    /// "Dernier Signal", 1.5 km x 1.5 km, in simple boxes. Streets follow a 50 m grid and are
    /// always free, so bots can go anywhere without a stored path. The same seed gives the same map.
    /// </summary>
    public class SignalMap : INavMap
    {
        public const float HalfSize = 750f;
        public const float Grid = 50f;
        private const int Side = 31;
        // Half of the buildable part of a block: it leaves 16 m wide streets.
        private const float Lot = 17f;

        public static readonly District[] Districts =
        {
            new District("Gare ensablée", -450f, 450f, 160f),
            new District("Serre géante", 450f, 450f, 160f),
            new District("Port asséché", -450f, -400f, 160f),
            new District("Barrage fissuré", 450f, -400f, 160f),
            new District("Cité néon", 0f, 50f, 190f),
            new District("Canyon", 0f, -500f, 170f)
        };

        private readonly List<GreyboxBox> boxes = new List<GreyboxBox>();
        private readonly System.Random random;

        public SignalMap(int seed)
        {
            random = new System.Random(seed);
            float size = HalfSize * 2f + 60f;
            boxes.Add(new GreyboxBox("Sol", new Vector3(0f, -0.5f, 0f), new Vector3(size, 1f, size), GreyboxColor.Sand));
            foreach (int side in new[] { -1, 1 })
            {
                float edge = side * (HalfSize + 20f);
                boxes.Add(new GreyboxBox("Falaise", new Vector3(edge, 20f, 0f), new Vector3(10f, 40f, size), GreyboxColor.Sand));
                boxes.Add(new GreyboxBox("Falaise", new Vector3(0f, 20f, edge), new Vector3(size, 40f, 10f), GreyboxColor.Sand));
            }

            for (int x = 0; x < Side - 1; x++)
            {
                for (int z = 0; z < Side - 1; z++)
                {
                    BuildLot(new Vector3((x + 0.5f) * Grid - HalfSize, 0f, (z + 0.5f) * Grid - HalfSize));
                }
            }
        }

        public IReadOnlyList<GreyboxBox> Boxes
        {
            get { return boxes; }
        }

        public static int DistrictAt(Vector3 point)
        {
            for (int i = 0; i < Districts.Length; i++)
            {
                if (Flat(Districts[i].Center - point) < Districts[i].Radius)
                {
                    return i;
                }
            }

            return -1;
        }

        public static float Flat(Vector3 v)
        {
            return Mathf.Sqrt(v.x * v.x + v.z * v.z);
        }

        // ---------- Streets ----------

        public int Count
        {
            get { return Side * Side; }
        }

        public Vector3 Node(int index)
        {
            return new Vector3(index % Side * Grid - HalfSize, 0f, index / Side * Grid - HalfSize);
        }

        public int Nearest(Vector3 point)
        {
            return Line(point.z) * Side + Line(point.x);
        }

        public NavLinkKind KindOf(int from, int to)
        {
            return NavLinkKind.Walk;
        }

        public bool FindPath(int start, int goal, List<int> path)
        {
            path.Clear();
            path.Add(start);
            int x = start % Side;
            int z = start / Side;
            int goalX = goal % Side;
            int goalZ = goal / Side;

            // Always shorten the longest side first: the route stays close to a straight line.
            while (x != goalX || z != goalZ)
            {
                int dx = goalX - x;
                int dz = goalZ - z;
                if (Mathf.Abs(dx) >= Mathf.Abs(dz))
                {
                    x += dx > 0 ? 1 : -1;
                }
                else
                {
                    z += dz > 0 ? 1 : -1;
                }

                path.Add(z * Side + x);
            }

            return true;
        }

        private static int Line(float value)
        {
            float line = Mathf.Clamp((value + HalfSize) / Grid + 0.5f, 0f, Side - 1f);
            return (int)line;
        }

        // ---------- Buildings ----------

        private void BuildLot(Vector3 c)
        {
            switch (DistrictAt(c))
            {
                case 0: // Buried train cars, side by side.
                    for (int i = -1; i <= 1; i++)
                    {
                        if (random.Next(4) > 0)
                        {
                            Add("Wagon", c, Range(-3f, 3f), i * 10f, 24f, 3.2f, 3f, GreyboxColor.Orange);
                        }
                    }

                    break;
                case 1: // Greenhouse frames.
                    foreach (int sx in new[] { -1, 1 })
                    {
                        foreach (int sz in new[] { -1, 1 })
                        {
                            Add("Pilier", c, sx * 15f, sz * 15f, 1.2f, 12f, 1.2f, GreyboxColor.Turquoise);
                        }
                    }

                    boxes.Add(new GreyboxBox("Verriere", c + Vector3.up * 12.2f, new Vector3(33f, 0.4f, 33f), GreyboxColor.Turquoise));
                    Add("Bac", c, -5f, Range(-6f, 6f), 3f, 1.1f, 14f, GreyboxColor.Concrete);
                    Add("Bac", c, 5f, Range(-6f, 6f), 3f, 1.1f, 14f, GreyboxColor.Concrete);
                    break;
                case 2: // Containers, some of them stacked, all climbable from the lowest.
                    for (int i = 0; i < 4; i++)
                    {
                        float x = i % 2 == 0 ? -8f : 8f;
                        float z = i < 2 ? -8f : 8f;
                        int high = 1 + random.Next(3);
                        Add("Conteneur", c, x, z, 12f, high * 2.3f, 3f, (GreyboxColor)(2 + random.Next(3)));
                    }

                    break;
                case 3: // The dam: a thick wall, broken by the streets.
                    float wall = Mathf.Abs(c.x - Districts[3].Center.x) < 30f ? 26f : 5f;
                    Add("Barrage", c, 0f, 0f, wall > 10f ? 34f : 14f, wall, 12f, GreyboxColor.Concrete);
                    break;
                case 4: // Neon towers.
                    float height = Range(14f, 48f);
                    Add("Tour", c, 0f, 0f, Range(18f, 28f), height, Range(18f, 28f), GreyboxColor.Dark);
                    Add("Enseigne", c, -16f, Range(-10f, 10f), 0.6f, Range(5f, 12f), 1.5f, random.Next(2) == 0 ? GreyboxColor.Turquoise : GreyboxColor.Orange);
                    break;
                case 5: // Rock walls.
                    Add("Roche", c, 0f, 0f, 34f, Range(18f, 34f), 34f, GreyboxColor.Sand);
                    break;
                default:
                    if (random.Next(3) == 0)
                    {
                        Add("Ruine", c, Range(-8f, 8f), Range(-8f, 8f), Range(4f, 14f), Range(1.2f, 5f), Range(4f, 14f), GreyboxColor.Concrete);
                    }

                    break;
            }
        }

        private void Add(string name, Vector3 lot, float x, float z, float width, float height, float depth, GreyboxColor color)
        {
            x = Mathf.Clamp(x, -Lot + width * 0.5f, Lot - width * 0.5f);
            z = Mathf.Clamp(z, -Lot + depth * 0.5f, Lot - depth * 0.5f);
            boxes.Add(new GreyboxBox(name, lot + new Vector3(x, height * 0.5f, z), new Vector3(width, height, depth), color));
        }

        private float Range(float min, float max)
        {
            return min + (float)random.NextDouble() * (max - min);
        }
    }
}
