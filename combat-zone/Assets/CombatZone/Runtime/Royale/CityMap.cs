using System;
using System.Collections.Generic;
using UnityEngine;

namespace CombatZone
{
    public enum CityMaterial
    {
        Pavement, Grass, Yard, Brick, OldBrick, Cream, Grey, Concrete, Facade, Metal, GreenMetal, Wood, Tiles, Roof, Inside, Crate, Container, Dark, Granite,
        Asphalt, RoofTile, Slate, Stone, Rock
    }

    /// <summary>Upright box. Sides are measured in its frame, heights in the world.</summary>
    public struct CityBox
    {
        public Vector3 Min;
        public Vector3 Max;
        public CityMaterial Material;
        // -1: stops people but is not drawn.
        public int Tint;
        public int Lot;
        public bool Indoor;
        public int Frame;
    }

    public enum PropKind
    {
        Car, Van, Lamp, Tree, Bush, Barrier, Bin, Crate, Barrel, Sofa, Table, Shelf, Carton, Hydrant, Ammo, Bench, Rack, Desk, Bed, Trash, MilitaryCrate, Cooler, Shop,
        Pine, Boulder, Rock, Shrub
    }

    public struct CityProp
    {
        public PropKind Kind;
        public Vector3 Position;
        public float Yaw;
        public int Lot;
        public int Variant;
    }

    public enum ShapeKind
    {
        // From A to B, radius R0 then R1.
        Cylinder,
        // Middle of the base A, sizes B, turned by R0 degrees. R1: how far it goes over the walls.
        // The tens of the tint are the material of the end walls.
        Gable,
        // Middle A, radius R0, height R1.
        Dome,
        // From A to B, square, R0 wide.
        Beam
    }

    /// <summary>What boxes cannot draw: roofs, towers, pipes, cranes.</summary>
    public struct CityShape
    {
        public ShapeKind Kind;
        public Vector3 A;
        public Vector3 B;
        public float R0;
        public float R1;
        public CityMaterial Material;
        public int Tint;
    }

    /// <summary>A building seen from far away.</summary>
    public struct CityShell
    {
        public Vector3 Min;
        public Vector3 Max;
        public CityMaterial Material;
        public int Tint;
        public int Lot;
        public int Floors;
        public int Frame;
        public Vector3 Center;
    }

    public enum DetailKind
    {
        Window, Shutters, Balcony, ShopWindow, ShopSign, Door, Stack, Tank, Aerial, Dormer
    }

    /// <summary>Something seen on a wall. It turns its back to the building.</summary>
    public struct CityDetail
    {
        public DetailKind Kind;
        public Vector3 Position;
        public float Yaw;
        public int Tint;
    }

    public class CityPlace
    {
        public string Name;
        public Vector3 Center;
        public float Radius;

        public CityPlace(string name, float x, float z, float radius)
        {
            Name = name;
            Center = new Vector3(x, 0f, z);
            Radius = radius;
        }
    }

    /// <summary>
    /// The island: hills, a coast, winding roads and ten different places. Always the same for a
    /// given number. Where things go is in CityPlan.cs; this file knows how to build them.
    /// </summary>
    public partial class CityMap : INavMap
    {
        public const float Half = 400f;
        public const float Storey = 3.2f;
        private const float Base = 0.13f;
        private const float Wall = 0.25f;

        public readonly CityLand Land = new CityLand();
        public readonly List<CityFrame> Frames = new List<CityFrame>();
        // Middle and reach of each group of boxes drawn together.
        public readonly List<Vector3> Lots = new List<Vector3>();
        public readonly List<CityBox> Boxes = new List<CityBox>();
        public readonly List<CityProp> Props = new List<CityProp>();
        public readonly List<CityShell> Shells = new List<CityShell>();
        public readonly List<CityShape> Shapes = new List<CityShape>();
        public readonly List<CityDetail> Details = new List<CityDetail>();
        public readonly List<Vector3> LootSpots = new List<Vector3>();
        public readonly List<Vector3> Shops = new List<Vector3>();
        // Two arenas, each with two ends.
        public readonly List<Vector3> ArenaSpawns = new List<Vector3>();
        public readonly CityWorld World;

        private readonly List<Vector3> nodes = new List<Vector3>();
        private readonly List<List<int>> links = new List<List<int>>();
        private readonly Dictionary<int, List<int>> buckets = new Dictionary<int, List<int>>();
        // Points in front of the doors, to join to the open ground.
        private readonly List<int> doors = new List<int>();
        private readonly System.Random random;
        private readonly int cityNodes;

        // The thing being built: its place, the height of its ground and its group.
        private CityFrame frame;
        private int frameIndex;
        private float frameYaw;
        private float frameY;
        private int lot;

        public CityMap(int seed)
        {
            random = new System.Random(seed);
            // Frame 0: the world itself.
            Frame(0f, 0f, 0f);
            MakeRoads();
            MakePlaces();
            MakeNature();
            Land.Finish();
            MakeEdge();
            World = new CityWorld(Land, Frames, Boxes, -Half - 80f, 720f, -Half - 80f, Half + 80f);
            MakePaths();
            cityNodes = nodes.Count;
            // The arenas come last: their points are not part of the island.
            NewLot(620f, 0f, 110f);
            MakeArena(620f, -60f);
            MakeArena(620f, 60f);
            World = new CityWorld(Land, Frames, Boxes, -Half - 80f, 720f, -Half - 80f, Half + 80f);
            for (int i = cityNodes; i < nodes.Count; i++)
            {
                Remember(i);
            }

            cost = new float[nodes.Count];
            from = new int[nodes.Count];
            stamp = new int[nodes.Count];
            closed = new bool[nodes.Count];
        }

        private float Range(float a, float b)
        {
            return a + (float)random.NextDouble() * (b - a);
        }

        private bool Chance(float p)
        {
            return random.NextDouble() < p;
        }

        // ---------- Tools ----------

        private void Frame(float x, float z, float degrees)
        {
            frame = new CityFrame(x, z, degrees);
            frameYaw = degrees;
            frameY = 0f;
            frameIndex = Frames.Count;
            Frames.Add(frame);
        }

        private void NewLot(float x, float z, float reach)
        {
            lot = Lots.Count;
            Lots.Add(new Vector3(x, reach, z));
        }

        private Vector3 At(float x, float y, float z)
        {
            Vector3 p = frame.ToWorld(new Vector3(x, y, z));
            p.y += frameY;
            return p;
        }

        private void Box(float x0, float x1, float y0, float y1, float z0, float z1, CityMaterial material, int tint = 0, bool indoor = false)
        {
            Boxes.Add(new CityBox
            {
                Min = new Vector3(Mathf.Min(x0, x1), y0 + frameY, Mathf.Min(z0, z1)),
                Max = new Vector3(Mathf.Max(x0, x1), y1 + frameY, Mathf.Max(z0, z1)),
                Material = material, Tint = tint, Lot = lot, Indoor = indoor, Frame = frameIndex
            });
        }

        /// <summary>Something that cannot be seen but stops people.</summary>
        private void Solid(float x0, float x1, float y0, float y1, float z0, float z1)
        {
            Box(x0, x1, y0, y1, z0, z1, CityMaterial.Dark, -1);
        }

        // Half sizes of what stops players and bullets, by kind.
        private static readonly Vector3[] PropSize =
        {
            new Vector3(0.92f, 1.4f, 2.1f), new Vector3(1f, 2.1f, 2.3f), new Vector3(0.12f, 5f, 0.12f), new Vector3(0.2f, 3.5f, 0.2f), Vector3.zero,
            new Vector3(0.95f, 0.85f, 0.3f), new Vector3(0.3f, 0.95f, 0.3f), new Vector3(0.5f, 0.85f, 0.4f), new Vector3(0.3f, 0.9f, 0.3f),
            new Vector3(0.95f, 0.8f, 0.45f), new Vector3(0.6f, 0.75f, 0.4f), new Vector3(0.5f, 1.8f, 0.2f), new Vector3(0.3f, 0.5f, 0.3f),
            new Vector3(0.18f, 0.8f, 0.18f), new Vector3(0.25f, 0.3f, 0.15f), new Vector3(0.9f, 0.8f, 0.35f), new Vector3(0.6f, 1.9f, 0.25f),
            new Vector3(0.8f, 0.76f, 0.4f), new Vector3(0.5f, 0.6f, 1f), Vector3.zero, new Vector3(0.6f, 0.75f, 0.4f), new Vector3(0.45f, 0.8f, 0.25f),
            new Vector3(1.3f, 2.3f, 0.6f), new Vector3(0.22f, 5f, 0.22f), new Vector3(1.5f, 1.7f, 1.3f), Vector3.zero, Vector3.zero
        };

        public static Vector3 SizeOf(PropKind kind)
        {
            return PropSize[(int)kind];
        }

        /// <param name="turn">Quarter turns inside the building.</param>
        private void Prop(PropKind kind, float x, float y, float z, int turn = 0, float loose = 0f, bool indoor = false)
        {
            Props.Add(new CityProp { Kind = kind, Position = At(x, y, z), Yaw = frameYaw + (turn & 3) * 90f + Range(-loose, loose), Lot = lot, Variant = random.Next(1000) });
            Vector3 s = PropSize[(int)kind];
            if (s.y <= 0f)
            {
                return;
            }

            float hx = (turn & 1) == 0 ? s.x : s.z;
            float hz = (turn & 1) == 0 ? s.z : s.x;
            Solid(x - hx, x + hx, y, y + s.y, z - hz, z + hz);
        }

        private void Shape(ShapeKind kind, Vector3 a, Vector3 b, float r0, float r1, CityMaterial material, int tint = 0)
        {
            Shapes.Add(new CityShape { Kind = kind, A = a, B = b, R0 = r0, R1 = r1, Material = material, Tint = tint });
        }

        /// <summary>An upright round thing that stops people. With r1 of 0 it ends in a point.</summary>
        private void Round(float x, float z, float y0, float y1, float r0, float r1, CityMaterial material, int tint = 0, bool solid = true)
        {
            Shape(ShapeKind.Cylinder, At(x, y0, z), At(x, y1, z), r0, r1, material, tint);
            if (!solid)
            {
                return;
            }

            // Three turned squares make a good circle.
            CityFrame keep = frame;
            int index = frameIndex;
            float yaw = frameYaw;
            float height = frameY;
            Vector3 c = At(x, 0f, z);
            float r = Mathf.Max(r0, r1);
            for (int i = 0; i < (r > 1f ? 3 : 1); i++)
            {
                Frame(c.x, c.z, yaw + i * 30f);
                frameY = height;
                Solid(-r * 0.94f, r * 0.94f, y0, y1, -r * 0.42f, r * 0.42f);
                Solid(-r * 0.42f, r * 0.42f, y0, y1, -r * 0.94f, r * 0.94f);
            }

            frame = keep;
            frameIndex = index;
            frameYaw = yaw;
            frameY = height;
        }

        private void Beam(float x0, float y0, float z0, float x1, float y1, float z1, float wide, CityMaterial material, int tint = 0)
        {
            Shape(ShapeKind.Beam, At(x0, y0, z0), At(x1, y1, z1), wide, 0f, material, tint);
        }

        /// <summary>A roof with two slopes, its ridge along x.</summary>
        private void Gable(float x0, float x1, float z0, float z1, float y, float high, CityMaterial material, int tint, CityMaterial wall, float over = 0.5f)
        {
            Vector3 size = new Vector3(x1 - x0, high, z1 - z0);
            Shape(ShapeKind.Gable, At((x0 + x1) * 0.5f, y, (z0 + z1) * 0.5f), size, frameYaw, over, material, tint % 10 + 10 * (int)wall);
            const int Steps = 5;
            for (int i = 0; i < Steps; i++)
            {
                float inset = (z1 - z0) * 0.5f * i / Steps;
                Solid(x0, x1, y + high * i / Steps, y + high * (i + 1) / Steps, z0 + inset, z1 - inset);
            }

        }

        private int NewNode(Vector3 p)
        {
            nodes.Add(p);
            links.Add(new List<int>());
            return nodes.Count - 1;
        }

        private int Point(float x, float y, float z)
        {
            return NewNode(At(x, y, z));
        }

        private void Link(int a, int b)
        {
            links[a].Add(b);
            links[b].Add(a);
        }

        private void Spots(float y, params float[] list)
        {
            for (int i = 0; i < list.Length; i += 2)
            {
                LootSpots.Add(At(list[i], y, list[i + 1]));
            }
        }

        private void Shell(float x0, float x1, float high, float z0, float z1, CityMaterial material, int tint, int floors)
        {
            Shells.Add(new CityShell
            {
                Min = new Vector3(x0, frameY, z0), Max = new Vector3(x1, frameY + Base + high, z1),
                Material = material, Tint = tint, Lot = lot, Floors = floors, Frame = frameIndex, Center = At((x0 + x1) * 0.5f, 0f, (z0 + z1) * 0.5f)
            });
        }

        // ---------- Buildings ----------

        // What the current building looks like. Chosen without the shared random, so that the city stays the same.
        private bool shutters;
        private bool balconies;

        /// <param name="nx">Direction out of the building.</param>
        private void Detail(DetailKind kind, float x, float y, float z, float nx, float nz, int tint)
        {
            Vector3 n = At(nx, 0f, nz) - At(0f, 0f, 0f);
            Details.Add(new CityDetail { Kind = kind, Position = At(x, y, z), Yaw = Mathf.Atan2(n.x, n.z) * Mathf.Rad2Deg, Tint = tint });
        }

        private void RoofThing(DetailKind kind, float x, float y, float z)
        {
            Detail(kind, x, y, z, 0f, -1f, 0);
            float wide = kind == DetailKind.Stack ? 1f : kind == DetailKind.Tank ? 1.15f : 0.65f;
            float deep = kind == DetailKind.Stack ? 0.32f : wide;
            Solid(x - wide, x + wide, y, y + (kind == DetailKind.Tank ? 4.4f : kind == DetailKind.Stack ? 1.6f : 0.25f), z - deep, z + deep);
        }

        /// <summary>A stone band all around the building.</summary>
        private void Band(float right, float back, float y0, float y1, float wide, CityMaterial material, int tint)
        {
            Box(-right - wide, right + wide, y0, y1, -back - wide, -back, material, tint);
            Box(-right - wide, right + wide, y0, y1, back, back + wide, material, tint);
            Box(-right - wide, -right, y0, y1, -back, back, material, tint);
            Box(right, right + wide, y0, y1, -back, back, material, tint);
        }

        /// <summary>Width along x, door on the -z side. Rooms in a row, stairs along the +x wall.</summary>
        private void Building(float w, float d, int floors, CityMaterial skin, int tint, bool pitched = false)
        {
            float right = w * 0.5f;
            float front = -d * 0.5f;
            float back = d * 0.5f;
            float hub = right - 4.5f;
            const float Run = 0.3f;
            const int Steps = 11;
            const float Flight = Run * Steps;
            float stair0 = -Flight * 0.5f;
            float stair1 = stair0 + Flight;
            float stairX = right - Wall - 1.5f;
            float line = stair0 - 0.8f;
            bool shop = floors > 2 && Chance(0.6f);
            int doorBay = (int)(w / 3f) - 2;
            int look = (int)Mathf.Abs(frame.X * 7f + frame.Z * 3f) + tint;
            Box(-right, right, -2.5f, Base - 0.01f, front, back, CityMaterial.Stone, 0);
            shutters = floors <= 5 && skin != CityMaterial.Facade && skin != CityMaterial.Concrete && look % 3 != 0;
            balconies = floors >= 3 && look % 2 == 0;
            int stairs = pitched ? floors - 1 : floors;

            int previousTop = -1;
            for (int f = 0; f < floors; f++)
            {
                float y = Base + f * Storey;
                Side(-right, right, front, y, true, skin, tint, f == 0 ? doorBay : -1, f == 0 && shop);
                Side(-right, right, back - Wall, y, true, skin, tint, f == 0 ? doorBay : -1, false);
                Side(front + Wall, back - Wall, -right, y, false, skin, tint, -1, false);
                Side(front + Wall, back - Wall, right - Wall, y, false, skin, tint, -2, false);

                CityMaterial floor = f == 0 ? CityMaterial.Tiles : CityMaterial.Wood;
                if (f == 0)
                {
                    Box(-right + Wall, right - Wall, Base, y + 0.02f, front + Wall, back - Wall, floor, 0, true);
                }
                else
                {
                    Slab(-right + Wall, right - Wall, front + Wall, back - Wall, y, stairX, stair0, stair1, floor, true);
                }

                for (int s = 0; s < Steps && f < stairs; s++)
                {
                    float top = y + (s + 1) * Storey / Steps;
                    Box(stairX, right - Wall, top - Storey / Steps - 0.12f, top, stair0 + s * Run, stair0 + (s + 1) * Run, CityMaterial.Concrete, 0, true);
                }

                // Rooms.
                int hubNode = Point(hub, y, line);
                int bottom = Point(right - Wall - 0.75f, y, line);
                Link(hubNode, bottom);
                if (previousTop >= 0)
                {
                    int side = Point(hub, y, stair1 + 0.8f);
                    Link(previousTop, side);
                    Link(side, hubNode);
                }

                if (f < stairs)
                {
                    previousTop = Point(right - Wall - 0.75f, y + Storey, stair1 + 0.8f);
                    Link(bottom, previousTop);
                }

                int last = hubNode;
                float room1 = right - 6f;
                for (float x = room1; x > -right + 2.9f; x -= 6f)
                {
                    float next = Mathf.Max(-right + Wall, x - 6f);
                    // A wall with a doorway on the walking line.
                    Box(x - 0.08f, x + 0.08f, y, y + Storey - 0.2f, front + Wall, line - 0.65f, CityMaterial.Inside, 0, true);
                    Box(x - 0.08f, x + 0.08f, y, y + Storey - 0.2f, line + 0.65f, back - Wall, CityMaterial.Inside, 0, true);
                    Box(x - 0.08f, x + 0.08f, y + 2.2f, y + Storey - 0.2f, line - 0.65f, line + 0.65f, CityMaterial.Inside, 0, true);
                    int room = Point((x + next) * 0.5f, y, line);
                    Link(last, room);
                    last = room;
                    Furnish(next + 0.2f, x - 0.2f, front + Wall, back - Wall, y, line);
                }

                if (f == 0)
                {
                    int door = Point(hub, y, front - 1.6f);
                    int behind = Point(hub, y, back + 1.6f);
                    int hall = Point(hub, y, stair1 + 0.8f);
                    Link(door, hubNode);
                    Link(hubNode, hall);
                    Link(hall, behind);
                    int corner = Point(right + 1.8f, y, back + 1.6f);
                    int corner2 = Point(right + 1.8f, y, front - 1.6f);
                    Link(behind, corner);
                    Link(corner, corner2);
                    Link(corner2, door);
                    doors.Add(door);
                    doors.Add(behind);
                }
            }

            float roof = Base + floors * Storey;
            if (pitched)
            {
                Box(-right, right, roof - 0.2f, roof, front, back, CityMaterial.Wood, 0, true);
                Gable(-right, right, front, back, roof, d * 0.42f, tint % 3 == 2 ? CityMaterial.Slate : CityMaterial.RoofTile, tint, skin);
                float stack = -right + 2.2f;
                Box(stack, stack + 0.8f, roof, roof + d * 0.42f + 1f, 1.2f, 1.9f, CityMaterial.OldBrick);
                if (look % 3 != 0)
                {
                    // Small windows in the roof, on both slopes.
                    for (float p = -right + 4.6f; p < right - 1.5f; p += 4.4f)
                    {
                        Detail(DetailKind.Dormer, p, roof + 1.2f * 0.84f, front + 1.2f, 0f, -1f, 0);
                        Detail(DetailKind.Dormer, p, roof + 1.2f * 0.84f, back - 1.2f, 0f, 1f, 0);
                    }
                }

                Shell(-right, right, floors * Storey, front, back, skin, tint, floors);
                return;
            }

            Slab(-right, right, front, back, roof, stairX, stair0, stair1, CityMaterial.Roof, false);
            const float P = 0.9f;
            Box(-right, right, roof, roof + P, front, front + Wall, skin, tint);
            Box(-right, right, roof, roof + P, back - Wall, back, skin, tint);
            Box(-right, -right + Wall, roof, roof + P, front + Wall, back - Wall, skin, tint);
            Box(right - Wall, right, roof, roof + P, front + Wall, back - Wall, skin, tint);
            RoofThing(look % 3 == 1 ? DetailKind.Tank : look % 3 == 2 ? DetailKind.Stack : DetailKind.Aerial, -right + 3.2f, roof, 1.5f);
            RoofThing(look % 2 == 0 ? DetailKind.Stack : DetailKind.Aerial, right - 6.5f, roof, front + 2f);
            Prop(PropKind.Cooler, -1f, roof, back - 1.2f);
            LootSpots.Add(At(0f, roof, -1.5f));
            int up = Point(hub, roof, stair1 + 0.8f);
            int up2 = Point(-right + 3f, roof, line);
            Link(previousTop, up);
            Link(up, up2);
            Band(right, back, roof + P - 0.05f, roof + P + 0.12f, 0.16f, CityMaterial.Concrete, 1);
            Band(right, back, roof - 0.22f, roof - 0.04f, 0.09f, CityMaterial.Concrete, 1);
            if (floors > 1)
            {
                Band(right, back, Base + Storey - 0.3f, Base + Storey - 0.08f, 0.09f, CityMaterial.Concrete, 1);
            }

            Shell(-right, right, floors * Storey + P, front, back, skin, tint, floors);
        }

        /// <summary>A floor with the stair opening, and a rail next to the hole.</summary>
        private void Slab(float x0, float x1, float z0, float z1, float y, float hole, float h0, float h1, CityMaterial material, bool indoor)
        {
            Box(x0, hole, y - 0.2f, y, z0, z1, material, 0, indoor);
            Box(hole, x1, y - 0.2f, y, z0, h0, material, 0, indoor);
            Box(hole, x1, y - 0.2f, y, h1, z1, material, 0, indoor);
            Box(hole - 0.06f, hole, y, y + 0.95f, h0, h1, CityMaterial.Dark, 0, indoor);
        }

        /// <summary>One side of one floor: bays of 3 m with a window, a door or nothing.</summary>
        /// <param name="door">Bay with the door, -1 for none, -2 for a wall without windows.</param>
        private void Side(float a, float b, float at, float y, bool alongX, CityMaterial skin, int tint, int door, bool shop)
        {
            int bays = Mathf.Max(1, (int)((b - a) / 3f + 0.01f));
            float size = (b - a) / bays;
            float half = shop ? 1.15f : 0.75f;
            float sill = shop ? 0.45f : 0.95f;
            const float Top = 2.35f;
            void Piece(float p0, float p1, float y0, float y1)
            {
                if (p1 - p0 < 0.01f)
                {
                    return;
                }

                if (alongX)
                {
                    Box(p0, p1, y + y0, y + y1, at, at + Wall, skin, tint);
                }
                else
                {
                    Box(at, at + Wall, y + y0, y + y1, p0, p1, skin, tint);
                }
            }

            if (door == -2)
            {
                Piece(a, b, 0f, Storey);
                return;
            }

            float outward = at < 0f ? -1f : 1f;
            float face = at < 0f ? at : at + Wall;
            void Add(DetailKind kind, float p, float high)
            {
                Detail(kind, alongX ? p : face, y + high, alongX ? face : p, alongX ? 0f : outward, alongX ? outward : 0f, tint);
            }

            if (shop)
            {
                Add(DetailKind.ShopSign, (a + b) * 0.5f, Top);
            }

            Piece(a, b, Top, Storey);
            float strip = a;
            float pier = a;
            for (int i = 0; i < bays; i++)
            {
                float c = a + (i + 0.5f) * size;
                if (i == door)
                {
                    Piece(strip, c - 0.8f, 0f, sill);
                    strip = c + 0.8f;
                    Piece(pier, c - 0.8f, sill, Top);
                    pier = c + 0.8f;
                    Add(DetailKind.Door, c, 0f);
                }
                else
                {
                    bool balcony = balconies && alongX && y > Storey && i % 2 == 0;
                    Add(shop ? DetailKind.ShopWindow : DetailKind.Window, c, sill);
                    if (balcony)
                    {
                        Add(DetailKind.Balcony, c, 0f);
                        // Real enough to stand on.
                        float near = Mathf.Min(face, face + outward);
                        Box(c - 1.2f, c + 1.2f, y - 0.14f, y, near, near + 1f, CityMaterial.Dark, -1);
                        float rail = outward < 0f ? near : near + 0.95f;
                        Box(c - 1.2f, c + 1.2f, y, y + 0.95f, rail, rail + 0.05f, CityMaterial.Dark, -1);
                    }

                    if (shutters && !shop && !balcony)
                    {
                        Add(DetailKind.Shutters, c, sill);
                    }

                    Piece(pier, c - half, sill, Top);
                    pier = c + half;
                }
            }

            Piece(strip, b, 0f, sill);
            Piece(pier, b, sill, Top);
        }

        private void Furnish(float x0, float x1, float z0, float z1, float y, float line)
        {
            float mid = (x0 + x1) * 0.5f;
            switch (random.Next(5))
            {
                case 0:
                    Prop(PropKind.Sofa, mid, y, z1 - 0.7f, 2, 0f, true);
                    Prop(PropKind.Table, mid, y, z1 - 2.2f, 0, 0f, true);
                    break;
                case 1:
                    Prop(PropKind.Bed, x0 + 0.8f, y, z1 - 1.3f, 0, 0f, true);
                    Prop(PropKind.Shelf, x1 - 0.8f, y, z1 - 0.4f, 0, 0f, true);
                    break;
                case 2:
                    Prop(PropKind.Desk, mid, y, z1 - 1f, 0, 0f, true);
                    Prop(PropKind.Rack, x0 + 0.8f, y, z1 - 0.4f, 0, 0f, true);
                    break;
                case 3:
                    Prop(PropKind.Carton, x1 - 0.6f, y, z1 - 0.6f, 0, 0f, true);
                    Prop(PropKind.Carton, x1 - 1.4f, y, z1 - 0.6f, 1, 0f, true);
                    Prop(PropKind.Crate, x0 + 0.8f, y, z1 - 0.7f, 0, 0f, true);
                    break;
            }

            LootSpots.Add(At(Range(x0 + 0.8f, x1 - 0.8f), y, line + Range(0.8f, 1.5f)));
            if (z0 + 0.9f < line - 1.2f)
            {
                LootSpots.Add(At(mid, y, z0 + 0.9f));
            }
        }

        // ---------- Duel arena ----------

        private void MakeArena(float x, float z)
        {
            Frame(x, z, 0f);
            frameY = CityLand.FarGround;
            // An old boiler room, deep under the island.
            const float W = 17f;
            const float D = 10f;
            Box(-W, W, -0.5f, 0.05f, -D, D, CityMaterial.Concrete, 6, true);
            for (int s = -1; s <= 1; s += 2)
            {
                Box(-W, W, 0f, 5f, s * D - 0.2f, s * D + 0.2f, CityMaterial.OldBrick, 0, true);
                Box(s * W - 0.2f, s * W + 0.2f, 0f, 5f, -D, D, CityMaterial.OldBrick, 0, true);
                Box(s * 9f - 0.2f, s * 9f + 0.2f, 0f, 2.4f, -5.5f, -1f, CityMaterial.Concrete, 6, true);
                Box(s * 9f - 0.2f, s * 9f + 0.2f, 0f, 2.4f, 3.2f, D, CityMaterial.Concrete, 6, true);
                Box(s * 4f - 1f, s * 4f + 1f, 0f, 1.1f, s * 5f - 0.5f, s * 5f + 0.5f, CityMaterial.Crate, 0, true);
                for (int k = -1; k <= 1; k++)
                {
                    Box(k * 8.5f - 0.35f, k * 8.5f + 0.35f, 0f, 5f, s * 7.6f - 0.35f, s * 7.6f + 0.35f, CityMaterial.Concrete, 7, true);
                    // Neon tubes.
                    Box(k * 8.5f - 1.2f, k * 8.5f + 1.2f, 4.55f, 4.62f, s * 3.4f - 0.1f, s * 3.4f + 0.1f, CityMaterial.Cream, 0);
                }

                Shape(ShapeKind.Cylinder, At(-W, 4.1f, s * 9.3f), At(W, 4.1f, s * 9.3f), 0.28f, 0.28f, CityMaterial.Metal, 2);
                Shape(ShapeKind.Cylinder, At(-W, 3.4f, s * 9.45f), At(W, 3.4f, s * 9.45f), 0.14f, 0.14f, CityMaterial.Container, 5);
                ArenaSpawns.Add(At(s * 14.5f, 0.05f, s * -3f));
            }

            // The boiler in the middle.
            Shape(ShapeKind.Cylinder, At(-2.6f, 1.35f, 0f), At(2.6f, 1.35f, 0f), 1.1f, 1.1f, CityMaterial.Metal, 5);
            Shape(ShapeKind.Cylinder, At(1.4f, 2.2f, 0f), At(1.4f, 5f, 0f), 0.35f, 0.35f, CityMaterial.Metal, 5);
            Box(-2f, -1.4f, 0f, 0.6f, -0.9f, 0.9f, CityMaterial.Dark, 0, true);
            Box(1.4f, 2f, 0f, 0.6f, -0.9f, 0.9f, CityMaterial.Dark, 0, true);
            Solid(-2.6f, 2.6f, 0f, 2.4f, -1f, 1f);
            Prop(PropKind.Barrel, 6.4f, 0.05f, 8.4f, 0, 0f, true);
            Prop(PropKind.Barrel, -6.4f, 0.05f, -8.4f, 0, 0f, true);
            Prop(PropKind.MilitaryCrate, -5.5f, 0.05f, 4.8f, 0, 10f, true);
            Prop(PropKind.MilitaryCrate, 5.5f, 0.05f, -4.8f, 0, 10f, true);
            Box(-W, W, 5f, 5.2f, -D, D, CityMaterial.Concrete, 7, true);
            for (int i = 0; i < 5; i++)
            {
                float px = -14f + i * 7f;
                int low = Point(px, 0f, -7f);
                int high = Point(px, 0f, 2f);
                Link(low, high);
                if (i > 0)
                {
                    Link(low, low - 2);
                    Link(high, high - 2);
                }
            }
        }

        // ---------- Paths ----------

        private readonly float[] cost;
        private readonly int[] from;
        private readonly int[] stamp;
        private readonly bool[] closed;
        private int search;
        private readonly List<KeyValuePair<float, int>> heap = new List<KeyValuePair<float, int>>();

        public int Count
        {
            get { return cityNodes; }
        }

        public Vector3 Node(int index)
        {
            return nodes[index];
        }

        public NavLinkKind KindOf(int a, int b)
        {
            return NavLinkKind.Walk;
        }

        private static int Bucket(float x, float z)
        {
            return ((int)(x + 1000f) / 15) * 1000 + (int)(z + 1000f) / 15;
        }

        public int Nearest(Vector3 point)
        {
            int best = 0;
            float bestDistance = float.MaxValue;
            for (int ring = 0; ring < 60; ring++)
            {
                for (int i = -ring; i <= ring; i++)
                {
                    for (int j = -ring; j <= ring; j++)
                    {
                        if (Mathf.Max(Mathf.Abs(i), Mathf.Abs(j)) != ring
                            || !buckets.TryGetValue(Bucket(point.x, point.z) + i * 1000 + j, out List<int> list))
                        {
                            continue;
                        }

                        foreach (int n in list)
                        {
                            Vector3 d = nodes[n] - point;
                            float distance = d.x * d.x + d.z * d.z + d.y * d.y * 16f;
                            if (distance < bestDistance)
                            {
                                bestDistance = distance;
                                best = n;
                            }
                        }
                    }
                }

                if (bestDistance < ring * ring * 225f)
                {
                    break;
                }
            }

            return best;
        }

        public bool FindPath(int start, int goal, List<int> path)
        {
            path.Clear();
            search++;
            heap.Clear();
            cost[start] = 0f;
            from[start] = -1;
            stamp[start] = search;
            closed[start] = false;
            Push(0f, start);
            Vector3 end = nodes[goal];
            while (heap.Count > 0)
            {
                int n = Pop();
                if (closed[n])
                {
                    continue;
                }

                closed[n] = true;
                if (n == goal)
                {
                    for (int k = goal; k >= 0; k = from[k])
                    {
                        path.Add(k);
                    }

                    path.Reverse();
                    return true;
                }

                foreach (int m in links[n])
                {
                    float c = cost[n] + (nodes[m] - nodes[n]).magnitude;
                    if (stamp[m] == search && c >= cost[m])
                    {
                        continue;
                    }

                    stamp[m] = search;
                    closed[m] = false;
                    cost[m] = c;
                    from[m] = n;
                    // Slightly greedy: far fewer points visited, paths nearly as short.
                    Push(c + (end - nodes[m]).magnitude * 1.3f, m);
                }
            }

            return false;
        }

        private void Push(float key, int value)
        {
            heap.Add(new KeyValuePair<float, int>(key, value));
            int i = heap.Count - 1;
            while (i > 0 && heap[(i - 1) / 2].Key > heap[i].Key)
            {
                Swap(i, (i - 1) / 2);
                i = (i - 1) / 2;
            }
        }

        private int Pop()
        {
            int value = heap[0].Value;
            heap[0] = heap[heap.Count - 1];
            heap.RemoveAt(heap.Count - 1);
            int i = 0;
            while (true)
            {
                int small = i;
                for (int c = i * 2 + 1; c <= i * 2 + 2 && c < heap.Count; c++)
                {
                    small = heap[c].Key < heap[small].Key ? c : small;
                }

                if (small == i)
                {
                    return value;
                }

                Swap(i, small);
                i = small;
            }
        }

        private void Swap(int a, int b)
        {
            KeyValuePair<float, int> t = heap[a];
            heap[a] = heap[b];
            heap[b] = t;
        }
    }
}
