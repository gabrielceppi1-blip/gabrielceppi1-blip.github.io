using System;
using System.Collections.Generic;
using UnityEngine;

namespace CombatZone
{
    /// <summary>Where everything is on the island.</summary>
    public partial class CityMap
    {
        public static readonly CityPlace[] Places =
        {
            new CityPlace("Centre-ville", 0f, 10f, 125f), new CityPlace("Vieux village", -270f, 235f, 90f), new CityPlace("Port", 190f, -300f, 105f),
            new CityPlace("Usine", -120f, -195f, 90f), new CityPlace("Centrale", 275f, 140f, 80f), new CityPlace("Caserne", 130f, 360f, 80f),
            new CityPlace("Les Barres", -85f, 175f, 75f), new CityPlace("Stade", 145f, 160f, 62f), new CityPlace("Phare", -335f, -385f, 40f),
            new CityPlace("La Ferme", -335f, 30f, 65f)
        };

        // Flat areas where nature does not grow: frame, half sizes.
        private readonly List<KeyValuePair<CityFrame, Vector2>> pads = new List<KeyValuePair<CityFrame, Vector2>>();
        private static readonly CityMaterial[] Fronts = { CityMaterial.Brick, CityMaterial.OldBrick, CityMaterial.Cream, CityMaterial.Grey, CityMaterial.Concrete, CityMaterial.Facade };

        private void MakeRoads()
        {
            // The big loop.
            Street(9f, false, -385f, -150f, -330f, -138f, -215f, -105f, -140f, -72f, -78f, -65f, 0f, -65f, 78f, -65f, 150f, -88f, 225f, -120f, 330f, -100f, 392f, 0f, 385f, 130f, 330f, 235f,
                225f, 255f, 130f, 255f, 45f, 268f, -40f, 285f, -130f, 292f, -205f, 278f, -262f, 252f, -285f, 200f, -240f, 130f, -170f, 60f, -150f, -10f, -140f, -72f);
            // From the port to the barracks, through the town.
            Street(9f, false, 0f, -292f, 14f, -200f, 0f, -120f, 0f, -65f, 0f, 10f, 0f, 85f, 22f, 150f, 52f, 210f, 45f, 268f, 62f, 330f, 60f, 372f);
            Street(8f, false, 225f, -120f, 235f, -180f, 200f, -232f, 100f, -240f, 14f, -200f);
            Street(7f, false, 14f, -200f, -40f, -265f, -120f, -272f, -215f, -230f, -250f, -160f, -215f, -105f);
            Street(6f, true, -215f, -230f, -290f, -285f, -322f, -345f);
            Street(8f, false, 78f, 10f, 140f, 40f, 200f, 62f, 290f, 70f, 392f, 0f);
            Street(5f, true, -150f, -10f, -240f, 0f, -300f, 38f, -372f, 26f, -392f, -40f, -385f, -150f);
            // The streets of the town centre.
            Street(10.4f, false, 0f, -65f, 0f, 10f, 0f, 85f);
            Street(10.4f, false, -78f, -65f, 0f, -65f, 78f, -65f);
            Street(10.4f, false, -78f, -65f, -78f, 10f, -78f, 85f);
            Street(10.4f, false, 78f, -65f, 78f, 10f, 78f, 85f);
            Street(10.4f, false, -78f, 10f, 0f, 10f, 78f, 10f);
            Street(10.4f, false, -78f, 85f, 0f, 85f, 78f, 85f);
        }

        private const float TownTurn = -13f;

        /// <summary>A road; its points inside the town turn with the town.</summary>
        private void Street(float width, bool dirt, params float[] points)
        {
            CityFrame town = new CityFrame(0f, 10f, TownTurn);
            for (int i = 0; i < points.Length; i += 2)
            {
                if (Mathf.Abs(points[i]) < 79f && points[i + 1] > -66f && points[i + 1] < 86f)
                {
                    Vector3 p = town.ToWorld(new Vector3(points[i], 0f, points[i + 1] - 10f));
                    points[i] = p.x;
                    points[i + 1] = p.z;
                }
            }

            Land.Road(width, dirt, points);
        }

        /// <summary>A flat place to build on. Everything built next is measured from its middle.</summary>
        private void Pad(float x, float z, float degrees, float halfX, float halfZ, float blend = 12f)
        {
            Frame(x, z, degrees);
            // Halfway between the lowest and the highest ground, so that nothing is buried or left in the air.
            float low = 1000f;
            float high = -1000f;
            for (int i = -2; i <= 2; i++)
            {
                for (int j = -2; j <= 2; j++)
                {
                    Vector3 p = frame.ToWorld(new Vector3(halfX * i * 0.5f, 0f, halfZ * j * 0.5f));
                    float h = Land.Height(p.x, p.z);
                    low = Mathf.Min(low, h);
                    high = Mathf.Max(high, h);
                }
            }

            frameY = Land.Flatten(frame, halfX + 3f, halfZ + 3f, blend, Mathf.Max(2.2f, (low + high) * 0.5f));
            pads.Add(new KeyValuePair<CityFrame, Vector2>(frame, new Vector2(halfX, halfZ)));
        }

        /// <summary>A place inside the last flat area.</summary>
        private void Spot(CityFrame area, float height, float x, float z, float degrees, float reach)
        {
            Vector3 p = area.ToWorld(new Vector3(x, 0f, z));
            float turn = Mathf.Atan2(area.Sin, area.Cos) * Mathf.Rad2Deg;
            Frame(p.x, p.z, turn + degrees);
            frameY = height;
            NewLot(p.x, p.z, reach);
        }

        private void MakePlaces()
        {
            Town();
            Slabs();
            Port();
            Factory();
            Power();
            Barracks();
            Stadium();
            Lighthouse();
            Farm();
            Village();
            Station();
            Hamlets();
        }

        /// <summary>The worn floor of a site: an asphalt road in the middle, concrete slabs, bare earth between them.</summary>
        private void Ground(float halfX, float halfZ, float top)
        {
            Box(-halfX, halfX, -1f, top, -4f, 12f, CityMaterial.Asphalt);
            for (float x = -halfX; x < halfX - 1f; x += halfX * 0.5f)
            {
                for (int s = -1; s <= 1; s += 2)
                {
                    float far = s < 0 ? -halfZ : halfZ;
                    float near = s < 0 ? -4f : 12f;
                    Box(x, x + halfX * 0.5f, -1f, top - 0.01f, near, far, Chance(0.62f) ? CityMaterial.Concrete : CityMaterial.Asphalt, 6 + random.Next(2));
                }
            }
        }

        /// <summary>Low stone walls and hedges around the fields; some have fallen.</summary>
        private void Fields()
        {
            for (int i = 0; i < 95; i++)
            {
                float x = Range(-390f, 390f);
                float z = Range(-360f, 390f);
                float turn = random.Next(4) * 90f + CityLand.Noise(x / 160f, z / 160f) * 50f;
                CityFrame way = new CityFrame(x, z, turn);
                int parts = random.Next(4, 11);
                bool hedge = Chance(0.45f);
                for (int k = 0; k < parts; k++)
                {
                    Vector3 p = way.ToWorld(new Vector3(k * 4f, 0f, 0f));
                    if (!Free(p.x, p.z, 5f) || Land.FromRoad(p.x, p.z) < 4f || CityLand.Coast(p.x, p.z) < 45f || Mathf.Abs(p.x) > 400f || Mathf.Abs(p.z) > 400f)
                    {
                        break;
                    }

                    if (Chance(0.12f))
                    {
                        continue;
                    }

                    if (hedge)
                    {
                        Wild(Chance(0.8f) ? PropKind.Bush : PropKind.Tree, p.x, p.z);
                        Vector3 q = way.ToWorld(new Vector3(k * 4f + 1.6f, 0f, 0.4f));
                        Wild(PropKind.Bush, q.x, q.z);
                        continue;
                    }

                    // Each piece follows the ground.
                    Frame(p.x, p.z, turn);
                    lot = -1;
                    float a = Land.Height(p.x, p.z);
                    Vector3 end = way.ToWorld(new Vector3(k * 4f + 4f, 0f, 0f));
                    float b = Land.Height(end.x, end.z);
                    Box(0f, 2f, Mathf.Min(a, b) - 1f, a * 0.75f + b * 0.25f + 0.85f, -0.22f, 0.22f, CityMaterial.Stone, random.Next(3));
                    Box(2f, 4f, Mathf.Min(a, b) - 1f, a * 0.25f + b * 0.75f + Range(0.5f, 0.95f), -0.22f, 0.22f, CityMaterial.Stone, random.Next(3));
                }
            }
        }

        private void Station(PropKind kind, float x, float z, int turn)
        {
            Prop(PropKind.Shop, x, 0f, z, turn);
            float a = turn * 90f * Mathf.Deg2Rad;
            // People stand on the open side.
            Shops.Add(At(x + Mathf.Sin(a) * 1.9f, 0f, z + Mathf.Cos(a) * 1.9f));
        }

        // ---------- Town centre ----------

        private void Town()
        {
            Pad(0f, 10f, TownTurn, 116f, 88f, 34f);
            CityFrame area = frame;
            float h = frameY;
            for (int bx = -1; bx <= 1; bx += 2)
            {
                for (int bz = -1; bz <= 1; bz += 2)
                {
                    float cx = bx * 39f;
                    float cz = bz * 37.5f;
                    Spot(area, h, cx, cz, 0f, 48f);
                    Box(-34f, 34f, -1f, Base, -32.5f, 32.5f, CityMaterial.Pavement);
                    if (bx == 1 && bz == 1)
                    {
                        Square();
                        continue;
                    }

                    // Four buildings around a yard, never quite the same.
                    Box(-26f, 26f, Base, Base + 0.02f, -9f, 9f, Chance(0.5f) ? CityMaterial.Grass : CityMaterial.Yard);
                    Court();
                    int tower = bx * 2 + bz;
                    for (int i = 0; i < 4; i++)
                    {
                        bool top = i >= 2;
                        float w = 24f + 3f * random.Next(2);
                        bool tall = tower == -3 && i == 0 || tower == -1 && i == 3;
                        Spot(area, h, cx + ((i & 1) == 0 ? -1f : 1f) * (32.5f - w * 0.5f), cz + (top ? 1f : -1f) * 22.5f, top ? 180f : 0f, 24f);
                        Building(w, tall ? 18f : 15f, tall ? 11 : random.Next(3, 7), tall ? CityMaterial.Facade : Fronts[random.Next(Fronts.Length)], random.Next(6));
                    }
                }
            }

            // Along the outer side of the ring of streets, facing it.
            float[] sides = { -96f, 90f, 96f, 270f };
            for (int s = 0; s < 4; s += 2)
            {
                for (int i = -1; i <= 1; i++)
                {
                    bool low = i == 0;
                    Spot(area, h, sides[s] + (sides[s] > 0f ? 0f : 0f), i * 36f - 2f, sides[s] > 0f ? 90f : 270f, 24f);
                    if (low && s == 0)
                    {
                        Box(-13f, 13f, -1f, Base, -10f, 10f, CityMaterial.Pavement);
                        Garden(-12f, 12f, -9f, 9f, 7);
                        Station(PropKind.Shop, 0f, -6f, 2);
                        continue;
                    }

                    Box(-15f, 15f, -1f, Base - 0.02f, -11.5f, 9f, CityMaterial.Pavement);
                    Building(24f + 3f * random.Next(2), 15f, random.Next(3, 6), Fronts[random.Next(Fronts.Length)], random.Next(6));
                }
            }

            Frame(0f, 10f, TownTurn);
            frameY = h;
            StreetFurniture(-78f, -75f, -78f, 75f);
            StreetFurniture(0f, -75f, 0f, 75f);
            StreetFurniture(78f, -75f, 78f, 75f);
            StreetFurniture(-78f, 0f, 78f, 0f);
            StreetFurniture(-78f, 75f, 78f, 75f);
            StreetFurniture(-78f, -75f, 78f, -75f);
        }

        private void Square()
        {
            // The great square: a fountain, an obelisk, trees and a café.
            Box(-33f, 33f, Base, Base + 0.03f, -31.5f, 31.5f, CityMaterial.Granite);
            Round(0f, 0f, 0f, 0.75f, 7f, 7f, CityMaterial.Stone);
            Round(0f, 0f, 0.75f, 2.2f, 2.2f, 1.6f, CityMaterial.Stone);
            Shape(ShapeKind.Cylinder, At(0f, 2.2f, 0f), At(0f, 15f, 0f), 0.95f, 0.5f, CityMaterial.Granite);
            Shape(ShapeKind.Cylinder, At(0f, 15f, 0f), At(0f, 16.4f, 0f), 0.5f, 0f, CityMaterial.Metal);
            Solid(-0.8f, 0.8f, 2f, 15f, -0.8f, 0.8f);
            for (int i = 0; i < 12; i++)
            {
                float a = i * 30f * Mathf.Deg2Rad;
                float x = Mathf.Sin(a) * 25f;
                float z = Mathf.Cos(a) * 24f;
                Prop(PropKind.Tree, x, Base, z);
                if (i % 2 == 0)
                {
                    Prop(PropKind.Bench, Mathf.Sin(a + 0.2f) * 13f, Base, Mathf.Cos(a + 0.2f) * 13f, i % 3 == 0 ? 0 : 1);
                }
            }

            // Improvised walls: the island has been abandoned.
            for (int i = 0; i < 5; i++)
            {
                Prop(PropKind.Barrier, -20f + i * 2.1f, Base, -17f);
                Prop(PropKind.Barrier, 14f + i * 2.1f, Base, 14f);
            }

            Station(PropKind.Shop, 0f, -13f, 2);
            Spots(Base, 5f, 11f, -9f, 5f, 16f, -8f, -17f, 12f);
        }

        private void Court()
        {
            Prop(PropKind.Tree, Range(-20f, -8f), Base, Range(-4f, 4f));
            Prop(PropKind.Tree, Range(8f, 20f), Base, Range(-4f, 4f));
            Garden(-24f, 24f, -7f, 7f, 5);
            Spots(Base, 0f, 0f, -14f, 5f, 15f, -5f);
        }

        /// <summary>Lamps, parked cars and small things along a street, from one crossing to another.</summary>
        private void StreetFurniture(float x0, float z0, float x1, float z1)
        {
            float length = Mathf.Sqrt((x1 - x0) * (x1 - x0) + (z1 - z0) * (z1 - z0));
            float dx = (x1 - x0) / length;
            float dz = (z1 - z0) / length;
            bool alongZ = Mathf.Abs(dz) > 0.5f;
            PropKind[] small = { PropKind.Hydrant, PropKind.Bin, PropKind.Bench, PropKind.Trash, PropKind.Bin, PropKind.Barrier };
            for (float at = 10f; at < length - 8f; at += 6.5f)
            {
                // Not on a crossing.
                float middle = Mathf.Abs(at - length * 0.5f);
                if (middle < 10f)
                {
                    continue;
                }

                float side = Chance(0.5f) ? 1f : -1f;
                float x = x0 + dx * at + dz * side * 3f;
                float z = z0 + dz * at + dx * side * 3f;
                if (Chance(0.36f))
                {
                    Prop(Chance(0.2f) ? PropKind.Van : PropKind.Car, x, 0f, z, (alongZ ? 0 : 1) + (side > 0f ? 0 : 2), 4f);
                }
                else if (Chance(0.4f))
                {
                    Prop(small[random.Next(small.Length)], x + dz * side * 1.7f, Base, z + dx * side * 1.7f, alongZ ? 1 : 0);
                }

                if ((int)(at / 6.5f) % 3 == 0)
                {
                    Prop(PropKind.Lamp, x0 + dx * at - dz * 4.9f, Base, z0 + dz * at - dx * 4.9f, alongZ ? 2 : 3);
                }
            }
        }

        private void Garden(float x0, float x1, float z0, float z1, int count)
        {
            PropKind[] kinds = { PropKind.Tree, PropKind.Bush, PropKind.Crate, PropKind.Barrel, PropKind.MilitaryCrate, PropKind.Shrub, PropKind.Bush, PropKind.Bench };
            for (int i = 0; i < count; i++)
            {
                Prop(kinds[random.Next(kinds.Length)], Range(x0, x1), Base, Range(z0, z1), random.Next(4), 20f);
            }
        }

        // ---------- Housing estate ----------

        private void Slabs()
        {
            Pad(-85f, 184f, 14f, 54f, 56f, 30f);
            CityFrame area = frame;
            float h = frameY;
            float[] place = { -12f, -44f, 0f, 8f, 30f, 2f, 180f, 6f, -8f, 42f, 0f, 9f };
            Spot(area, h, 0f, 0f, 0f, 70f);
            Box(-50f, 50f, -1f, 0.08f, 10f, 28f, CityMaterial.Asphalt);
            for (int i = 0; i < 9; i++)
            {
                if (Chance(0.6f))
                {
                    Prop(PropKind.Car, -40f + i * 9f, 0.08f, 17f, 0, 5f);
                }
            }

            Prop(PropKind.Lamp, -30f, 0f, 9f);
            Prop(PropKind.Lamp, 34f, 0f, 9f);
            Station(PropKind.Shop, -45f, -8f, 1);
            // The children's playground.
            Round(-22f, 0f, 0f, 2.6f, 0.1f, 0.1f, CityMaterial.Container, 0);
            Round(-16f, 0f, 0f, 2.6f, 0.1f, 0.1f, CityMaterial.Container, 0);
            Beam(-22f, 2.6f, 0f, -16f, 2.6f, 0f, 0.12f, CityMaterial.Container, 0);
            Garden(-48f, 48f, -30f, -18f, 9);
            for (int i = 0; i < 3; i++)
            {
                int k = i * 4;
                Spot(area, h, place[k], place[k + 1], place[k + 2], 36f);
                Box(-26f, 26f, -1f, Base - 0.02f, -9f, 9f, CityMaterial.Pavement);
                Building(i == 1 ? 36f : 45f, 12f, (int)place[k + 3], i == 1 ? CityMaterial.Concrete : CityMaterial.Facade, i * 2 + 1);
            }
        }

        // ---------- Harbour ----------

        private void Port()
        {
            Pad(195f, -292f, 0f, 92f, 42f, 14f);
            frameY = Land.Flatten(frame, 95f, 45f, 14f, 3f);
            CityFrame area = frame;
            float h = frameY;
            Spot(area, h, 0f, 0f, 0f, 105f);
            Box(-92f, 92f, -1f, 0.1f, -48f, -20f, CityMaterial.Concrete, 6);
            Box(-92f, 92f, -1f, 0.1f, -20f, 40f, CityMaterial.Asphalt);
            Box(-92f, 92f, -11f, 0.35f, -50f, -48f, CityMaterial.Stone);
            for (int i = -8; i <= 8; i++)
            {
                Round(i * 11f, -47f, 0.1f, 0.75f, 0.28f, 0.36f, CityMaterial.Dark);
            }

            // Rows of containers with alleys between them.
            for (int row = 0; row < 5; row++)
            {
                for (int column = 0; column < 9; column++)
                {
                    float x = -84f + column * 13.5f + (row % 2) * 3f;
                    float z = -26f + row * 8.5f;
                    if (Chance(0.2f) || x > 32f && row > 1)
                    {
                        continue;
                    }

                    int high = Chance(0.45f) ? Chance(0.4f) ? 3 : 2 : 1;
                    for (int k = 0; k < high; k++)
                    {
                        float shift = k * Range(-0.4f, 0.4f);
                        Box(x - 3.05f + shift, x + 3.05f + shift, 0.1f + k * 2.6f, 2.68f + k * 2.6f, z - 1.22f, z + 1.22f, CityMaterial.Container, random.Next(6));
                    }

                    LootSpots.Add(At(x + Range(-2f, 2f), 0.1f, z + 2.6f));
                }
            }

            Station(PropKind.Shop, 38f, 5f, 3);
            for (int i = 0; i < 10; i++)
            {
                Prop(i % 3 == 0 ? PropKind.MilitaryCrate : i % 3 == 1 ? PropKind.Crate : PropKind.Barrel, Range(-88f, 88f), 0.1f, Range(-44f, -34f), random.Next(4), 25f);
            }

            Crane(area, h, -45f);
            Crane(area, h, 25f);
            Hall(area, h, 66f, 20f, 90f, 34f, 20f, 8f, CityMaterial.Metal, 1);
            Ship(area, h);
        }

        private void Crane(CityFrame area, float h, float x)
        {
            Spot(area, h, x, -38f, 0f, 60f);
            const CityMaterial M = CityMaterial.Container;
            for (int sx = -1; sx <= 1; sx += 2)
            {
                for (int sz = -1; sz <= 1; sz += 2)
                {
                    Beam(sx * 8f, 0f, sz * 7f, sx * 7f, 24f, sz * 6f, 1.1f, M, 3);
                    Solid(sx * 8f - 0.6f, sx * 8f + 0.6f, 0f, 24f, sz * 7f - 0.6f, sz * 7f + 0.6f);
                }

                Beam(sx * 8f, 3f, -7f, sx * 8f, 3f, 7f, 0.8f, M, 3);
                Beam(sx * 7.6f, 12f, -6.5f, sx * 7.6f, 12f, 6.5f, 0.6f, M, 3);
                Beam(sx * 8f, 3f, -7f, sx * 7.6f, 12f, 6.5f, 0.35f, M, 3);
                // The long arm over the water.
                Beam(sx * 3f, 25f, 22f, sx * 3f, 25f, -46f, 1f, M, 3);
                Beam(sx * 3f, 25f, -44f, 0f, 37f, -6f, 0.25f, M, 3);
                Beam(sx * 3f, 25f, 20f, 0f, 37f, -6f, 0.25f, M, 3);
                Beam(sx * 3f, 25f, -6f, 0f, 37f, -6f, 0.7f, M, 3);
            }

            for (int i = 0; i <= 8; i++)
            {
                Beam(-3f, 25f, 22f - i * 8.5f, 3f, 25f, 22f - i * 8.5f, 0.4f, M, 3);
            }

            for (int sz = -1; sz <= 1; sz += 2)
            {
                Beam(-7f, 24f, sz * 6f, 7f, 24f, sz * 6f, 1.1f, M, 3);
            }

            Shape(ShapeKind.Beam, At(0f, 21f, -20f), At(0f, 23.6f, -20f), 2.4f, 0f, CityMaterial.Metal);
            Beam(-1f, 21f, -20f, -1f, 9f, -20f, 0.08f, CityMaterial.Dark);
            Beam(1f, 21f, -20f, 1f, 9f, -20f, 0.08f, CityMaterial.Dark);
            Box(-3f, 3f, 6.4f, 9f, -21.2f, -18.8f, M, 1);
        }

        private void Ship(CityFrame area, float h)
        {
            Spot(area, h, -5f, -62f, 0f, 62f);
            Land.Flatten(frame, 62f, 12f, 8f, -6f);
            pads.Add(new KeyValuePair<CityFrame, Vector2>(frame, new Vector2(70f, 40f)));
            const float L = 46f;
            Box(-L, L * 0.72f, -9f, 2.2f, -9f, 9f, CityMaterial.Container, 1);
            Box(L * 0.72f, L * 0.88f, -9f, 2.6f, -6.4f, 6.4f, CityMaterial.Container, 1);
            Box(L * 0.88f, L, -9f, 3f, -3f, 3f, CityMaterial.Container, 1);
            Box(-L, L * 0.72f, 2.2f, 2.3f, -9f, 9f, CityMaterial.Metal, 3);
            // Rails, open where the gangway arrives.
            Box(-L, L * 0.72f, 2.3f, 3.3f, -9f, -8.8f, CityMaterial.Metal);
            Box(-L, -3f, 2.3f, 3.3f, 8.8f, 9f, CityMaterial.Metal);
            Box(3f, L * 0.72f, 2.3f, 3.3f, 8.8f, 9f, CityMaterial.Metal);
            for (int i = 0; i < 7; i++)
            {
                Box(-1.2f, 1.2f, i * 0.33f - 0.1f, i * 0.33f + 0.3f, 13.2f - i * 0.7f, 14f - i * 0.7f, CityMaterial.Metal);
            }

            // The bridge.
            Box(-43f, -33f, 2.3f, 8.5f, -7f, 7f, CityMaterial.Metal, 0);
            Box(-42f, -34f, 8.5f, 11.5f, -8.5f, 8.5f, CityMaterial.Metal, 0);
            Box(-33.98f, -33.9f, 9.6f, 10.9f, -8f, 8f, CityMaterial.Dark);
            Round(-39f, 0f, 11.5f, 16f, 1.5f, 1.3f, CityMaterial.Container, 0);
            Shape(ShapeKind.Cylinder, At(-35.5f, 11.5f, 0f), At(-35.5f, 19f, 0f), 0.15f, 0.08f, CityMaterial.Metal);
            for (int i = 0; i < 7; i++)
            {
                for (int j = -1; j <= 1; j++)
                {
                    int high = random.Next(0, 4);
                    for (int k = 0; k < high; k++)
                    {
                        Box(-27f + i * 8f, -21f + i * 8f, 2.3f + k * 2.6f, 4.88f + k * 2.6f, j * 4.6f - 1.22f, j * 4.6f + 1.22f, CityMaterial.Container, random.Next(6));
                    }
                }
            }

            Spots(2.3f, 0f, 7.3f, -20f, 2.3f, 28f, -7.6f, 12f, 7.4f);
        }

        /// <summary>A big hall with two gates and a low roof with two slopes.</summary>
        private void Hall(CityFrame area, float h, float x, float z, float degrees, float w, float d, float high, CityMaterial skin, int tint)
        {
            Spot(area, h, x, z, degrees, Mathf.Max(w, d) * 0.6f + 3f);
            float W = w * 0.5f;
            float D = d * 0.5f;
            Box(-W, W, -2f, Base - 0.02f, -D, D, CityMaterial.Stone);
            for (int s = -1; s <= 1; s += 2)
            {
                float a = s < 0 ? -D : D - Wall;
                Box(-W, -2.6f, Base, high, a, a + Wall, skin, tint);
                Box(2.6f, W, Base, high, a, a + Wall, skin, tint);
                Box(-2.6f, 2.6f, 4.2f, high, a, a + Wall, skin, tint);
                float b = s < 0 ? -W : W - Wall;
                Box(b, b + Wall, Base, 2.6f, -D, D, skin, tint);
                Box(b, b + Wall, 3.8f, high, -D, D, skin, tint);
                for (float p = -D; p < D - 0.5f; p += d / 5f)
                {
                    Box(b, b + Wall, 2.6f, 3.8f, p, p + 0.5f, skin, tint);
                }
            }

            Box(-W, W, Base - 0.02f, Base + 0.01f, -D, D, CityMaterial.Concrete, 0, true);
            Gable(-W, W, -D, D, high, d * 0.16f, CityMaterial.Metal, tint, skin, 0.4f);
            for (float p = -W + 4f; p < W - 2f; p += 6f)
            {
                Beam(p, high - 0.2f, -D, p, high - 0.2f, D, 0.3f, CityMaterial.Dark);
            }

            Shell(-W, W, high - Base, -D, D, skin, tint, 0);
            for (float p = 5f; p < W - 1.4f; p += 2.6f)
            {
                Prop(PropKind.Rack, p, Base, D - 0.7f, 2, 0f, true);
                Prop(PropKind.Rack, -p, Base, -D + 0.7f, 0, 0f, true);
            }

            PropKind[] kinds = { PropKind.MilitaryCrate, PropKind.Crate, PropKind.Barrel };
            for (int i = 0; i < 8; i++)
            {
                Prop(kinds[i % 3], Range(4f, W - 2f) * (i < 4 ? 1f : -1f), Base, Range(-D + 3f, D - 3f), random.Next(2), 20f, true);
            }

            Box(5f, 8f, Base, 2f, -1.2f, 1.2f, CityMaterial.Crate, 0, true);
            Spots(Base, 3.5f, 3f, -3.5f, -3f, W - 3f, 1f, 3f - W, 1f, 0f, -D + 2f);
            int inside = Point(0f, Base, 0f);
            int front = Point(0f, 0f, -D - 2f);
            int back = Point(0f, 0f, D + 2f);
            Link(inside, front);
            Link(inside, back);
            doors.Add(front);
            doors.Add(back);
        }

        // ---------- Factory ----------

        private void Factory()
        {
            Pad(-122f, -192f, -12f, 74f, 54f, 26f);
            CityFrame area = frame;
            float h = frameY;
            Spot(area, h, 0f, 0f, 0f, 90f);
            Ground(72f, 52f, 0.06f);
            // Tanks, chimneys and the pipes between them.
            for (int i = 0; i < 3; i++)
            {
                for (int j = 0; j < 2; j++)
                {
                    float x = -56f + i * 15f;
                    float z = 24f + j * 15f;
                    Round(x, z, 0f, 9f, 6f, 6f, CityMaterial.Metal, i + j);
                    Shape(ShapeKind.Dome, At(x, 9f, z), Vector3.zero, 6f, 1.1f, CityMaterial.Metal, i + j);
                    Beam(x + 5.9f, 0f, z + 0.6f, x + 5.9f, 9.6f, z + 0.6f, 0.08f, CityMaterial.Dark);
                }
            }

            for (int i = 0; i < 2; i++)
            {
                float x = 8f + i * 11f;
                Round(x, 38f, 0f, 46f, 2.6f, 1.6f, CityMaterial.OldBrick);
                Shape(ShapeKind.Cylinder, At(x, 46f, 38f), At(x, 47.2f, 38f), 1.9f, 1.9f, CityMaterial.Concrete);
                Shape(ShapeKind.Cylinder, At(x, 36f, 38f), At(x, 37f, 38f), 2.1f, 2.1f, CityMaterial.Container, 0);
            }

            for (int i = 0; i < 3; i++)
            {
                float y = 5f + i * 0.8f;
                Shape(ShapeKind.Cylinder, At(-62f, y, 14f + i), At(44f, y, 14f + i), 0.32f, 0.32f, CityMaterial.Metal, i * 2);
            }

            for (float x = -60f; x <= 42f; x += 10f)
            {
                Beam(x, 0f, 13f, x, 6.8f, 13f, 0.35f, CityMaterial.Dark);
                Beam(x, 0f, 17f, x, 6.8f, 17f, 0.35f, CityMaterial.Dark);
                Beam(x, 4.5f, 13f, x, 4.5f, 17f, 0.3f, CityMaterial.Dark);
                Solid(x - 0.2f, x + 0.2f, 0f, 6.8f, 12.8f, 13.2f);
                Solid(x - 0.2f, x + 0.2f, 0f, 6.8f, 16.8f, 17.2f);
            }

            // Grain silos with a gallery on top.
            for (int i = 0; i < 4; i++)
            {
                Round(58f, -36f + i * 9.4f, 0f, 22f, 4.6f, 4.6f, CityMaterial.Concrete, 3);
            }

            Box(54.5f, 61.5f, 22f, 26f, -42f, -2f, CityMaterial.Metal, 2);
            Box(54f, 62f, 0f, 31f, -1f, 7f, CityMaterial.Concrete, 3);
            Station(PropKind.Shop, 30f, 5f, 0);
            for (int i = 0; i < 16; i++)
            {
                PropKind kind = i % 4 == 0 ? PropKind.MilitaryCrate : i % 4 == 1 ? PropKind.Barrel : i % 4 == 2 ? PropKind.Crate : PropKind.Barrier;
                Prop(kind, Range(-65f, 50f), 0.06f, Range(3f, 11f), random.Next(4), 25f);
            }

            Prop(PropKind.Van, 40f, 0.06f, 24f, 1, 10f);
            Spots(0.06f, -40f, 7f, -10f, 9f, 35f, 22f, 14f, 30f, -66f, 0f);
            Hall(area, h, -46f, -26f, 0f, 34f, 24f, 8f, CityMaterial.OldBrick, 0);
            Hall(area, h, -4f, -26f, 0f, 34f, 22f, 7f, CityMaterial.GreenMetal, 0);
            Spot(area, h, 33f, -30f, 90f, 24f);
            Building(24f, 12f, 3, CityMaterial.Brick, 1);
        }

        // ---------- Power station ----------

        private void Power()
        {
            Pad(275f, 145f, 20f, 62f, 50f, 34f);
            CityFrame area = frame;
            float h = frameY;
            Spot(area, h, 0f, 0f, 0f, 80f);
            Ground(60f, 48f, 0.06f);
            for (int i = 0; i < 2; i++)
            {
                CoolingTower(-32f + i * 50f, 20f);
            }

            // Transformers and the high-voltage line.
            for (int i = 0; i < 4; i++)
            {
                float x = 28f + i * 8f;
                Box(x - 2f, x + 2f, 0f, 3f, -14f, -11f, CityMaterial.Metal, 2);
                for (int k = -1; k <= 1; k++)
                {
                    Shape(ShapeKind.Cylinder, At(x + k, 3f, -12.5f), At(x + k, 4.6f, -12.5f), 0.22f, 0.12f, CityMaterial.Dark);
                }
            }

            Station(PropKind.Shop, -4f, -8f, 2);
            for (int i = 0; i < 12; i++)
            {
                Prop(i % 3 == 0 ? PropKind.Barrier : i % 3 == 1 ? PropKind.Crate : PropKind.Barrel, Range(-55f, 55f), 0.06f, Range(-10f, -5f), random.Next(4), 25f);
            }

            Spots(0.06f, -8f, 20f, 30f, -8f, 50f, -20f, -55f, -5f, -6f, 40f);
            Hall(area, h, -30f, -30f, 0f, 44f, 24f, 11f, CityMaterial.Concrete, 1);
            Spot(area, h, 22f, -32f, 0f, 24f);
            Building(24f, 12f, 4, CityMaterial.Facade, 1);
            Vector3 last = Vector3.zero;
            float[] line = { 330f, 100f, 395f, 60f, 345f, 10f, 300f, -40f, 240f, -75f, 205f, -160f };
            for (int i = 0; i < line.Length; i += 2)
            {
                Pylon(line[i], line[i + 1], ref last);
            }
        }

        private void CoolingTower(float x, float z)
        {
            const int Parts = 9;
            const float High = 58f;
            for (int i = 0; i < Parts; i++)
            {
                float a = (float)i / Parts;
                float b = (i + 1f) / Parts;
                Shape(ShapeKind.Cylinder, At(x, 3.5f + a * High, z), At(x, 3.5f + b * High, z), Waist(a), Waist(b), CityMaterial.Concrete, 1);
            }

            for (int i = 0; i < 20; i++)
            {
                float a = i * 18f * Mathf.Deg2Rad;
                float c = (i + 0.5f) * 18f * Mathf.Deg2Rad;
                Beam(x + Mathf.Sin(a) * 21.4f, 0f, z + Mathf.Cos(a) * 21.4f, x + Mathf.Sin(c) * 20.8f, 3.6f, z + Mathf.Cos(c) * 20.8f, 0.6f, CityMaterial.Concrete);
                Beam(x + Mathf.Sin(a) * 21.4f, 0f, z + Mathf.Cos(a) * 21.4f, x + Mathf.Sin(c - 0.314f) * 20.8f, 3.6f, z + Mathf.Cos(c - 0.314f) * 20.8f, 0.6f, CityMaterial.Concrete);
            }

            Round(x, z, 0f, 58f, 18.5f, 18.5f, CityMaterial.Dark, 0);
            Shapes.RemoveAt(Shapes.Count - 1);
            Shape(ShapeKind.Cylinder, At(x, 0f, z), At(x, 3.6f, z), 18.5f, 18.5f, CityMaterial.Dark);
        }

        private static float Waist(float t)
        {
            // Narrow at two thirds of the height.
            return 12.6f + 8.6f * (t < 0.7f ? (0.7f - t) * (0.7f - t) / 0.49f : (t - 0.7f) * (t - 0.7f) * 2.4f);
        }

        private void Pylon(float x, float z, ref Vector3 last)
        {
            Frame(x, z, 35f);
            frameY = Land.Height(x, z) - 0.3f;
            NewLot(x, z, 8f);
            for (int s = 0; s < 4; s++)
            {
                float a = s < 2 ? -1f : 1f;
                float b = s % 2 == 0 ? -1f : 1f;
                Beam(a * 2.4f, 0f, b * 2.4f, a * 0.5f, 22f, b * 0.5f, 0.24f, CityMaterial.Metal);
                Solid(a * 2.4f - 0.2f, a * 2.4f + 0.2f, 0f, 3f, b * 2.4f - 0.2f, b * 2.4f + 0.2f);
                float c = s % 2 == 0 ? a : -a;
                float d = s % 2 == 0 ? -b : b;
                for (int k = 0; k < 4; k++)
                {
                    float w0 = 2.4f - k * 0.43f;
                    float w1 = 2.4f - (k + 1) * 0.43f;
                    Beam(a * w0, k * 5f, b * w0, c * w1, k * 5f + 5f, d * w1, 0.12f, CityMaterial.Metal);
                }
            }

            Beam(-6f, 20f, 0f, 6f, 20f, 0f, 0.3f, CityMaterial.Metal);
            Beam(-4f, 23.5f, 0f, 4f, 23.5f, 0f, 0.3f, CityMaterial.Metal);
            Beam(0f, 22f, 0f, 0f, 26f, 0f, 0.3f, CityMaterial.Metal);
            Vector3 here = At(0f, 19.4f, 0f);
            if (last.y != 0f)
            {
                for (int w = -1; w <= 1; w += 2)
                {
                    Vector3 off = At(w * 5.6f, 19.4f, 0f) - here;
                    for (int i = 0; i < 6; i++)
                    {
                        float a = i / 6f;
                        float b = (i + 1) / 6f;
                        Vector3 p = Vector3.Lerp(last, here, a) + off - Vector3.up * (a * (1f - a) * 14f);
                        Vector3 q = Vector3.Lerp(last, here, b) + off - Vector3.up * (b * (1f - b) * 14f);
                        Shape(ShapeKind.Beam, p, q, 0.05f, 0f, CityMaterial.Dark);
                    }
                }
            }

            last = here;
        }

        // ---------- Barracks ----------

        private void Barracks()
        {
            Pad(135f, 362f, 6f, 68f, 48f, 32f);
            CityFrame area = frame;
            float h = frameY;
            Spot(area, h, 0f, 0f, 0f, 90f);
            Ground(64f, 44f, 0.06f);
            // The outer wall, with a gate to the west and a breach to the south.
            Box(-66f, 66f, -2f, 3f, 45.6f, 46f, CityMaterial.Concrete, 2);
            Box(65.6f, 66f, -2f, 3f, -46f, 46f, CityMaterial.Concrete, 2);
            Box(-66f, 8f, -2f, 3f, -46f, -45.6f, CityMaterial.Concrete, 2);
            Box(16f, 66f, -2f, 3f, -46f, -45.6f, CityMaterial.Concrete, 2);
            Box(-66f, -65.6f, -2f, 3f, -46f, 2f, CityMaterial.Concrete, 2);
            Box(-66f, -65.6f, -2f, 3f, 14f, 46f, CityMaterial.Concrete, 2);
            for (int i = 0; i < 3; i++)
            {
                Watchtower(i == 0 ? -60f : 60f, i == 2 ? -40f : 40f);
            }

            // Two radar domes and the landing circle.
            for (int i = 0; i < 2; i++)
            {
                float x = 34f + i * 17f;
                Round(x, 28f, 0f, 3.4f, 5f, 5f, CityMaterial.Concrete, 1);
                Shape(ShapeKind.Dome, At(x, 6.6f, 28f), Vector3.zero, 6.4f, 6.4f, CityMaterial.Cream, 1);
                Solid(x - 4.4f, x + 4.4f, 3.4f, 11f, 23.6f, 32.4f);
            }

            Shape(ShapeKind.Cylinder, At(40f, 0.02f, -22f), At(40f, 0.12f, -22f), 9f, 9f, CityMaterial.Asphalt);
            Shape(ShapeKind.Cylinder, At(-60f, 0f, 8f), At(-60f, 13f, 8f), 0.12f, 0.06f, CityMaterial.Metal);
            Station(PropKind.Shop, 5f, 6f, 2);
            for (int i = 0; i < 14; i++)
            {
                Prop(i % 3 == 0 ? PropKind.MilitaryCrate : i % 3 == 1 ? PropKind.Barrier : PropKind.Barrel, Range(-55f, 58f), 0.06f, Range(-8f, 12f), random.Next(4), 25f);
            }

            Prop(PropKind.Van, -20f, 0.06f, 4f, 1, 10f);
            Prop(PropKind.Van, -30f, 0.06f, 3f, 1, 10f);
            Spots(0.06f, 20f, 8f, -50f, 5f, 55f, 5f, 40f, -12f, 0f, 40f);
            Hall(area, h, 8f, 30f, 0f, 26f, 20f, 7f, CityMaterial.GreenMetal, 2);
            for (int i = 0; i < 3; i++)
            {
                Spot(area, h, i == 2 ? -36f : -44f + i * 38f, i == 2 ? 30f : -30f, i == 2 ? 180f : 0f, 24f);
                Building(24f, 12f, 2, i == 1 ? CityMaterial.Cream : CityMaterial.Grey, 2, true);
            }
        }

        private void Watchtower(float x, float z)
        {
            for (int a = -1; a <= 1; a += 2)
            {
                for (int b = -1; b <= 1; b += 2)
                {
                    Box(x + a * 1.6f - 0.12f, x + a * 1.6f + 0.12f, 0f, 9f, z + b * 1.6f - 0.12f, z + b * 1.6f + 0.12f, CityMaterial.Crate);
                    Beam(x + a * 1.6f, 0.4f, z + b * 1.6f, x + a * 1.6f, 5.4f, z - b * 1.6f, 0.14f, CityMaterial.Crate);
                    Beam(x + a * 1.6f, 0.4f, z + b * 1.6f, x - a * 1.6f, 5.4f, z + b * 1.6f, 0.14f, CityMaterial.Crate);
                }
            }

            Box(x - 1.9f, x + 1.9f, 5.6f, 5.8f, z - 1.9f, z + 1.9f, CityMaterial.Crate);
            Box(x - 1.9f, x + 1.9f, 5.8f, 6.9f, z - 1.9f, z - 1.8f, CityMaterial.Crate);
            Box(x - 1.9f, x + 1.9f, 5.8f, 6.9f, z + 1.8f, z + 1.9f, CityMaterial.Crate);
            Box(x - 1.9f, x - 1.8f, 5.8f, 6.9f, z - 1.9f, z + 1.9f, CityMaterial.Crate);
            Box(x + 1.8f, x + 1.9f, 5.8f, 6.9f, z - 1.9f, z + 1.9f, CityMaterial.Crate);
            Shape(ShapeKind.Gable, At(x, 9f, z), new Vector3(4f, 1.2f, 4f), frameYaw, 0.4f, CityMaterial.Metal, 4 + 10 * (int)CityMaterial.Metal);
        }

        // ---------- Stadium ----------

        private void Stadium()
        {
            Pad(150f, 160f, 8f, 56f, 52f, 26f);
            CityFrame area = frame;
            float h = frameY;
            Spot(area, h, 0f, 0f, 0f, 70f);
            Box(-34f, 34f, -1f, 0.04f, -22f, 22f, CityMaterial.Grass, 1);
            for (int s = -1; s <= 1; s += 2)
            {
                // Goals.
                Beam(s * 32f, 0f, -3.7f, s * 32f, 2.5f, -3.7f, 0.12f, CityMaterial.Cream);
                Beam(s * 32f, 0f, 3.7f, s * 32f, 2.5f, 3.7f, 0.12f, CityMaterial.Cream);
                Beam(s * 32f, 2.5f, -3.7f, s * 32f, 2.5f, 3.7f, 0.12f, CityMaterial.Cream);
                for (int t = -1; t <= 1; t += 2)
                {
                    // Floodlights.
                    Round(s * 52f, t * 44f, 0f, 27f, 0.6f, 0.35f, CityMaterial.Metal);
                    Beam(s * 52f - 2.5f, 27.6f, t * 44f + s * 2f, s * 52f + 2.5f, 27.6f, t * 44f - s * 2f, 2f, CityMaterial.Dark);
                }
            }

            Station(PropKind.Shop, 0f, -26f, 0);
            for (int i = 0; i < 8; i++)
            {
                Prop(i % 2 == 0 ? PropKind.Barrier : PropKind.MilitaryCrate, Range(-28f, 28f), 0.04f, Range(-16f, 16f), random.Next(4), 30f);
            }

            Spots(0.04f, 0f, 0f, 22f, 10f, -22f, -10f, -20f, 12f, 20f, -12f);
            const int Parts = 20;
            for (int i = 0; i < Parts; i++)
            {
                if (i % 5 == 0)
                {
                    continue;
                }

                float a = i * 360f / Parts;
                float rad = a * Mathf.Deg2Rad;
                // Not a circle: longer along x, like the pitch.
                Spot(area, h, Mathf.Sin(rad) * 46f, Mathf.Cos(rad) * 36f, a, 14f);
                const float W = 7.9f;
                for (int k = 0; k < 11; k++)
                {
                    Box(-W, W, k == 0 ? 0f : k * 0.42f - 0.3f, 0.5f + k * 0.42f, -5f + k * 0.85f, -4.15f + k * 0.85f, CityMaterial.Concrete, 1);
                    if (k % 2 == 1)
                    {
                        Box(-W + 0.8f, W - 0.8f, 0.5f + k * 0.42f, 0.78f + k * 0.42f, -4.55f + k * 0.85f, -4.2f + k * 0.85f, CityMaterial.Container, i % 2 == 0 ? 1 : 3);
                    }
                }

                Box(-W - 0.4f, W + 0.4f, 0f, 9.6f, 4.35f, 4.7f, CityMaterial.Concrete, 1);
                Beam(-W, 9.4f, 4.4f, -W, 11f, -4.5f, 0.4f, CityMaterial.Metal);
                Beam(W, 9.4f, 4.4f, W, 11f, -4.5f, 0.4f, CityMaterial.Metal);
                Shape(ShapeKind.Gable, At(0f, 10.2f, 0f), new Vector3(16.4f, 0.9f, 10f), frameYaw, 0f, CityMaterial.Metal, 10 * (int)CityMaterial.Metal);
                Spots(3f, 0f, 0.6f);
            }
        }

        // ---------- Lighthouse ----------

        private void Lighthouse()
        {
            Pad(-335f, -385f, 25f, 15f, 13f, 12f);
            CityFrame area = frame;
            float h = frameY;
            Spot(area, h, -5f, 3f, 0f, 20f);
            for (int i = 0; i < 7; i++)
            {
                float a = 3.6f - i * 0.21f;
                Round(0f, 0f, i * 3.6f, i * 3.6f + 3.6f, a, a - 0.21f, i % 2 == 0 ? CityMaterial.Cream : CityMaterial.Container, i % 2 == 0 ? 1 : 0, i == 0);
            }

            Solid(-2.2f, 2.2f, 3.6f, 25f, -2.2f, 2.2f);
            Shape(ShapeKind.Cylinder, At(0f, 25.2f, 0f), At(0f, 25.6f, 0f), 3.3f, 3.3f, CityMaterial.Dark);
            Shape(ShapeKind.Cylinder, At(0f, 25.6f, 0f), At(0f, 28f, 0f), 1.5f, 1.5f, CityMaterial.Inside);
            Shape(ShapeKind.Cylinder, At(0f, 28f, 0f), At(0f, 30f, 0f), 2f, 0f, CityMaterial.Container, 0);
            for (int i = 0; i < 10; i++)
            {
                float a = i * 36f * Mathf.Deg2Rad;
                Beam(Mathf.Sin(a) * 3.2f, 25.6f, Mathf.Cos(a) * 3.2f, Mathf.Sin(a) * 3.2f, 26.7f, Mathf.Cos(a) * 3.2f, 0.07f, CityMaterial.Metal);
            }

            Spots(0f, 6f, 0f, -5f, -4f);
            Station(PropKind.Shop, 0f, -7f, 2);
            Spot(area, h, 9f, -2f, 90f, 12f);
            Building(12f, 10f, 2, CityMaterial.Cream, 3, true);
        }

        // ---------- Farm and windmills ----------

        private void Farm()
        {
            Pad(-342f, 72f, 8f, 34f, 26f, 28f);
            CityFrame area = frame;
            float h = frameY;
            Spot(area, h, 0f, 0f, 0f, 45f);
            Box(-32f, 32f, -1f, 0.03f, -24f, 24f, CityMaterial.Yard, 1);
            Round(27f, 14f, 0f, 12f, 3f, 3f, CityMaterial.Metal, 0);
            Shape(ShapeKind.Dome, At(27f, 12f, 14f), Vector3.zero, 3f, 2f, CityMaterial.Metal, 0);
            Round(27f, 6.5f, 0f, 10f, 2.6f, 2.6f, CityMaterial.Metal, 1);
            Shape(ShapeKind.Dome, At(27f, 10f, 6.5f), Vector3.zero, 2.6f, 1.8f, CityMaterial.Metal, 1);
            for (int i = 0; i < 9; i++)
            {
                // Round bales.
                float x = Range(-28f, 20f);
                float z = Range(-22f, -16f);
                Shape(ShapeKind.Cylinder, At(x - 0.7f, 0.75f, z), At(x + 0.7f, 0.75f, z), 0.78f, 0.78f, CityMaterial.Yard, 2);
                Solid(x - 0.7f, x + 0.7f, 0f, 1.5f, z - 0.7f, z + 0.7f);
            }

            Station(PropKind.Shop, 5f, 0f, 2);
            Prop(PropKind.Van, 14f, 0.03f, -8f, 1, 15f);
            Spots(0.03f, 0f, -10f, 20f, 0f, -28f, 0f);
            Hall(area, h, -16f, 10f, 0f, 24f, 16f, 6f, CityMaterial.Crate, 0);
            Spot(area, h, 12f, 14f, 0f, 14f);
            Building(15f, 12f, 2, CityMaterial.Stone, 1, true);
            float[] mills = { -415f, 130f, -385f, 190f, -350f, 330f, -300f, 370f };
            for (int i = 0; i < mills.Length; i += 2)
            {
                Frame(mills[i], mills[i + 1], 30f);
                frameY = Land.Height(mills[i], mills[i + 1]) - 0.5f;
                NewLot(mills[i], mills[i + 1], 6f);
                Round(0f, 0f, 0f, 42f, 1.6f, 0.9f, CityMaterial.Cream, 0);
                Beam(0f, 42.6f, 2.4f, 0f, 42.6f, -2.2f, 1.7f, CityMaterial.Cream, 0);
                for (int b = 0; b < 3; b++)
                {
                    float a = (b * 120f + i * 17f) * Mathf.Deg2Rad;
                    Shape(ShapeKind.Cylinder, At(0f, 42.6f, -2.8f), At(Mathf.Sin(a) * 19f, 42.6f + Mathf.Cos(a) * 19f, -2.8f), 0.75f, 0.12f, CityMaterial.Cream, 0);
                }
            }
        }

        // ---------- Old village ----------

        private void Village()
        {
            // The church on its small square.
            Pad(-300f, 232f, 70f, 21f, 14f, 10f);
            CityFrame area = frame;
            float h = frameY;
            Spot(area, h, 0f, 0f, 0f, 30f);
            Box(-22f, 22f, -1.5f, 0.06f, -14f, 14f, CityMaterial.Granite);
            const float H = 8f;
            const CityMaterial M = CityMaterial.Stone;
            Box(-14f, 10f, 0f, H, 4.6f, 5f, M);
            Box(-14f, 10f, 0f, 2.4f, -5f, -4.6f, M);
            for (int i = 0; i < 6; i++)
            {
                Box(-14f + i * 4.4f, -11.6f + i * 4.4f, 2.4f, H, -5f, -4.6f, M);
                Box(-14.2f + i * 4.6f, -13.4f + i * 4.6f, 0f, 6f, 5f, 5.8f, M);
                Box(-14.2f + i * 4.6f, -13.4f + i * 4.6f, 0f, 6f, -5.8f, -5f, M);
            }

            Box(-14f, 10f, 6.6f, H, -5f, -4.6f, M);
            Box(9.6f, 10f, 0f, H, -5f, 5f, M);
            Box(-14f, -13.6f, 0f, H, -5f, -1f, M);
            Box(-14f, -13.6f, 0f, H, 1f, 5f, M);
            Box(-14f, -13.6f, 3f, H, -1f, 1f, M);
            Gable(-14f, 10f, -5f, 5f, H, 5.4f, CityMaterial.Slate, 0, M, 0.4f);
            // Bell tower, over the entrance.
            Box(-20f, -14f, 0f, 19f, 2.2f, 3f, M);
            Box(-20f, -14f, 0f, 19f, -3f, -2.2f, M);
            Box(-20f, -19.2f, 3f, 19f, -2.2f, 2.2f, M);
            Box(-14.8f, -14f, 3f, 19f, -2.2f, 2.2f, M);
            Box(-20.3f, -13.7f, 19f, 19.4f, -3.3f, 3.3f, M);
            Shape(ShapeKind.Cylinder, At(-17f, 19.4f, 0f), At(-17f, 31f, 0f), 4.1f, 0f, CityMaterial.Slate, 4);
            Box(-19f, 9f, 0.06f, 0.09f, -4.6f, 4.6f, CityMaterial.Tiles, 0, true);
            for (int i = 0; i < 5; i++)
            {
                Prop(PropKind.Bench, -10f + i * 3f, 0.09f, 2.6f, 1, 0f, true);
                Prop(PropKind.Bench, -10f + i * 3f, 0.09f, -2.6f, 1, 0f, true);
            }

            Spots(0.09f, 6f, 0f, -12f, 0f, 8f, 3f, -17f, 0f);
            int hall = Point(-5f, 0.09f, 0f);
            int porch = Point(-17f, 0.09f, 0f);
            int out_ = Point(-22f, 0f, 0f);
            Link(hall, porch);
            Link(porch, out_);
            Link(hall, Point(7f, 0.09f, 0f));
            doors.Add(out_);
            Station(PropKind.Shop, 16f, 8f, 3);
            // Houses on both sides of the winding road.
            Row(0, -205f, 278f, -285f, 200f, 24f);
            Row(0, -285f, 200f, -240f, 130f, 26f);
            float[] more = { -232f, 226f, 200f, -250f, 205f, 60f, -330f, 200f, 110f, -335f, 262f, 40f, -300f, 285f, 170f, -262f, 300f, 200f, -225f, 320f, 160f };
            for (int i = 0; i < more.Length; i += 3)
            {
                House(more[i], more[i + 1], more[i + 2]);
            }
        }

        /// <summary>Houses along a piece of a road.</summary>
        private void Row(int road, float x0, float z0, float x1, float z1, float gap)
        {
            List<Vector3> points = Land.Roads[road].Points;
            bool inside = false;
            float walked = 0f;
            int side = 1;
            for (int i = 1; i < points.Count - 1; i++)
            {
                Vector3 p = points[i];
                inside |= (p - new Vector3(x0, p.y, z0)).magnitude < 7f;
                if (!inside)
                {
                    continue;
                }

                Vector3 d = points[i + 1] - points[i - 1];
                walked += d.magnitude * 0.5f;
                if (walked > gap * 0.55f)
                {
                    walked = 0f;
                    side = -side;
                    float length = Mathf.Sqrt(d.x * d.x + d.z * d.z);
                    // Right of the road, then left; the door looks at the road.
                    float nx = d.z / length * side;
                    float nz = -d.x / length * side;
                    House(p.x + nx * 14.5f, p.z + nz * 14.5f, Mathf.Atan2(nx, nz) * Mathf.Rad2Deg);
                }

                if ((p - new Vector3(x1, p.y, z1)).magnitude < 7f)
                {
                    return;
                }
            }
        }

        private bool House(float x, float z, float degrees)
        {
            if (!Free(x, z, 10f) || Land.FromRoad(x, z) < 7.5f || CityLand.Coast(x, z) < 30f)
            {
                return false;
            }

            Pad(x, z, degrees, 8f, 7f, 7f);
            NewLot(x, z, 16f);
            CityMaterial[] skins = { CityMaterial.Cream, CityMaterial.Stone, CityMaterial.Grey, CityMaterial.Cream, CityMaterial.Brick };
            Building(12f + 3f * random.Next(2), 10f, random.Next(1, 3), skins[random.Next(skins.Length)], random.Next(6), true);
            Prop(Chance(0.5f) ? PropKind.Shrub : PropKind.Bush, -9f, 0f, -3f);
            Prop(Chance(0.5f) ? PropKind.Barrel : PropKind.Trash, 4f, 0f, 6.2f);
            // A low stone wall in front.
            Box(-9f, 0f, -1f, 0.95f, -8.2f, -7.8f, CityMaterial.Stone);
            Box(5f, 9f, -1f, 0.95f, -8.2f, -7.8f, CityMaterial.Stone);
            return true;
        }

        private void Station()
        {
            // Petrol station on the road to the harbour.
            Pad(172f, -62f, 24f, 17f, 13f, 10f);
            NewLot(172f, -62f, 24f);
            Box(-17f, 17f, -1f, 0.08f, -13f, 13f, CityMaterial.Asphalt);
            for (int s = -1; s <= 1; s += 2)
            {
                Box(s * 5f - 0.25f, s * 5f + 0.25f, 0f, 5f, -5.2f, -4.8f, CityMaterial.Metal);
                Box(s * 5f - 1.6f, s * 5f + 1.6f, 0.08f, 0.24f, -6f, -4f, CityMaterial.Concrete);
                Box(s * 5f - 1.2f, s * 5f - 0.5f, 0.24f, 1.8f, -5.3f, -4.7f, CityMaterial.Container, 0);
                Box(s * 5f + 0.5f, s * 5f + 1.2f, 0.24f, 1.8f, -5.3f, -4.7f, CityMaterial.Container, 0);
            }

            Box(-10f, 10f, 5f, 5.7f, -9f, -1f, CityMaterial.Metal);
            Box(-10.1f, 10.1f, 5.1f, 5.55f, -9.1f, -0.9f, CityMaterial.Container, 0);
            Round(15f, -11f, 0f, 8f, 0.18f, 0.18f, CityMaterial.Metal);
            Box(13.4f, 16.6f, 6f, 9.4f, -11.2f, -10.8f, CityMaterial.Container, 0);
            // The small shop behind.
            Side(-8f, 8f, 3f, 0.08f, true, CityMaterial.Cream, 1, 2, true);
            Side(-8f, 8f, 9.75f, 0.08f, true, CityMaterial.Cream, 1, 4, false);
            Side(3.25f, 9.75f, -8f, 0.08f, false, CityMaterial.Cream, 1, -2, false);
            Side(3.25f, 9.75f, 7.75f, 0.08f, false, CityMaterial.Cream, 1, -2, false);
            Box(-8.3f, 8.3f, 3.28f, 3.6f, 2.7f, 10.3f, CityMaterial.Roof);
            Box(-7.7f, 7.7f, 0.08f, 0.1f, 3.3f, 9.7f, CityMaterial.Tiles, 0, true);
            Prop(PropKind.Rack, -5f, 0.1f, 6.5f, 0, 0f, true);
            Prop(PropKind.Rack, 2f, 0.1f, 6.5f, 0, 0f, true);
            Prop(PropKind.Car, 5f, 0.08f, -7.6f, 1, 5f);
            Spots(0.1f, 0f, 8f, -6.5f, 5f, 6f, 5f);
            Station(PropKind.Shop, -13f, 5f, 1);
            int door = Point(-1.6f, 0f, 1.4f);
            Link(door, Point(-1.6f, 0.1f, 5f));
            doors.Add(door);
        }

        private void Hamlets()
        {
            // Lonely houses near the roads.
            int made = 0;
            for (int i = 0; i < 1500 && made < 38; i++)
            {
                CityRoad road = Land.Roads[random.Next(7)];
                int k = random.Next(1, road.Points.Count - 1);
                Vector3 p = road.Points[k];
                Vector3 d = road.Points[k + 1] - p;
                float length = Mathf.Sqrt(d.x * d.x + d.z * d.z);
                float side = Chance(0.5f) ? 1f : -1f;
                float away = Range(14f, 22f);
                float nx = d.z / length * side;
                float nz = -d.x / length * side;
                if (Mathf.Abs(p.x) < 385f && Mathf.Abs(p.z) < 385f && House(p.x + nx * away, p.z + nz * away, Mathf.Atan2(nx, nz) * Mathf.Rad2Deg + Range(-15f, 15f)))
                {
                    made++;
                }
            }
        }

        // ---------- Nature ----------

        private bool Free(float x, float z, float margin)
        {
            Vector3 p = new Vector3(x, 0f, z);
            foreach (KeyValuePair<CityFrame, Vector2> pad in pads)
            {
                Vector3 q = pad.Key.ToLocal(p);
                if (Mathf.Abs(q.x) < pad.Value.x + margin && Mathf.Abs(q.z) < pad.Value.y + margin)
                {
                    return false;
                }
            }

            return true;
        }

        private void Wild(PropKind kind, float x, float z)
        {
            Frame(0f, 0f, 0f);
            // One frame is enough for all straight things.
            Frames.RemoveAt(Frames.Count - 1);
            frameIndex = 0;
            lot = -1;
            Vector3 p = new Vector3(x, Land.Height(x, z) - 0.12f, z);
            Props.Add(new CityProp { Kind = kind, Position = p, Yaw = Range(0f, 360f), Lot = -1, Variant = random.Next(1000) });
            Vector3 s = PropSize[(int)kind];
            if (s.y > 0f)
            {
                Boxes.Add(new CityBox
                {
                    Min = new Vector3(x - s.x, p.y - 0.5f, z - s.z), Max = new Vector3(x + s.x, p.y + s.y, z + s.z), Material = CityMaterial.Dark, Tint = -1, Lot = -1, Frame = 0
                });
            }
        }

        private void MakeNature()
        {
            for (float x = -500f; x < 500f; x += 7.5f)
            {
                for (float z = -500f; z < 500f; z += 7.5f)
                {
                    float px = x + Range(-3.2f, 3.2f);
                    float pz = z + Range(-3.2f, 3.2f);
                    float coast = CityLand.Coast(px, pz);
                    if (coast < 12f)
                    {
                        if (coast > -14f && Chance(0.035f))
                        {
                            Wild(PropKind.Boulder, px, pz);
                        }

                        continue;
                    }

                    // Woods where the noise is high, lone trees elsewhere.
                    float wood = CityLand.Noise(px / 75f + 40f, pz / 75f + 11f);
                    float chance = wood > 0.6f ? 0.62f : wood > 0.48f ? 0.26f : 0.085f;
                    float roll = Range(0f, 1f);
                    if (roll > chance + 0.12f || !Free(px, pz, 2.5f) || Land.FromRoad(px, pz) < 3.4f)
                    {
                        continue;
                    }

                    bool high = Land.Height(px, pz) > 24f;
                    if (roll < chance && !Free(px, pz, 5.5f))
                    {
                        continue;
                    }

                    if (roll < chance)
                    {
                        Wild(Chance(high ? 0.75f : 0.3f) ? PropKind.Pine : PropKind.Tree, px, pz);
                    }
                    else if (roll < chance + 0.075f)
                    {
                        Wild(Chance(0.5f) ? PropKind.Shrub : PropKind.Bush, px, pz);
                    }
                    else
                    {
                        Wild(Chance(0.3f) ? PropKind.Boulder : PropKind.Rock, px, pz);
                    }
                }
            }

            Fields();
            // Things left on the roads, and crates to find in the countryside.
            foreach (CityRoad road in Land.Roads)
            {
                for (int i = 12; i < road.Points.Count - 12; i += 9)
                {
                    Vector3 p = road.Points[i];
                    Vector3 d = road.Points[i + 1] - p;
                    if (!Free(p.x, p.z, 6f) || Mathf.Abs(d.y) > 0.45f || !Chance(0.3f))
                    {
                        continue;
                    }

                    Frame(p.x, p.z, Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg);
                    frameY = Land.Height(p.x, p.z);
                    lot = -1;
                    if (Chance(0.55f))
                    {
                        Prop(Chance(0.25f) ? PropKind.Van : PropKind.Car, Range(-2f, 2f), 0f, 0f, 0, 0f);
                    }
                    else
                    {
                        Prop(PropKind.Barrier, -2.2f, 0f, 0f);
                        Prop(PropKind.Barrier, 1.6f, 0f, 1.2f);
                        Prop(PropKind.MilitaryCrate, 4.6f, 0f, 2f, 1);
                    }

                    LootSpots.Add(At(3.2f, 0.1f, 4.5f));
                }
            }
        }

        private void MakeEdge()
        {
            lot = -1;
            for (int turn = 0; turn < 4; turn++)
            {
                Frame(0f, 0f, turn * 90f);
                Solid(-Half - 20f, Half + 20f, -30f, 300f, Half + 10f, Half + 14f);
            }
        }

        // ---------- Paths over open ground ----------

        private void Remember(int node)
        {
            int key = Bucket(nodes[node].x, nodes[node].z);
            if (!buckets.TryGetValue(key, out List<int> list))
            {
                buckets[key] = list = new List<int>();
            }

            list.Add(node);
        }

        private bool Clear(Vector3 a, Vector3 b)
        {
            return !World.Blocked(a + Vector3.up * 0.5f, b + Vector3.up * 0.5f) && !World.Blocked(a + Vector3.up * 1.4f, b + Vector3.up * 1.4f);
        }

        private void MakePaths()
        {
            const float Gap = 9f;
            const int Count = 97;
            int[] grid = new int[Count * Count];
            for (int i = 0; i < Count; i++)
            {
                for (int j = 0; j < Count; j++)
                {
                    float x = (i - Count / 2) * Gap;
                    float z = (j - Count / 2) * Gap;
                    Vector3 p = new Vector3(x, Land.Height(x, z) + 0.02f, z);
                    int here = -1;
                    // The pavement is a little higher than the ground.
                    for (int k = 0; k < 2 && here < 0; k++)
                    {
                        if (p.y > 0.6f && !World.Overlaps(p, 1.8f))
                        {
                            here = NewNode(p);
                        }

                        p.y += 0.16f;
                    }

                    grid[i * Count + j] = here;
                    if (here < 0)
                    {
                        continue;
                    }

                    for (int d = 0; d < 4; d++)
                    {
                        int a = i - (d == 0 ? 0 : 1);
                        int b = j + (d == 0 ? -1 : d - 2);
                        int other = a < 0 || b < 0 || b >= Count ? -1 : grid[a * Count + b];
                        if (other >= 0 && Mathf.Abs(nodes[other].y - nodes[here].y) < Gap * 0.6f && Clear(nodes[here], nodes[other]))
                        {
                            Link(here, other);
                        }
                    }
                }
            }

            for (int i = 0; i < nodes.Count; i++)
            {
                Remember(i);
            }

            foreach (int door in doors)
            {
                int made = 0;
                Vector3 p = nodes[door];
                int i0 = (int)Mathf.Round(p.x / Gap) + Count / 2;
                int j0 = (int)Mathf.Round(p.z / Gap) + Count / 2;
                for (int ring = 0; ring < 3 && made < 2; ring++)
                {
                    for (int i = Mathf.Max(0, i0 - ring); i <= Mathf.Min(Count - 1, i0 + ring); i++)
                    {
                        for (int j = Mathf.Max(0, j0 - ring); j <= Mathf.Min(Count - 1, j0 + ring); j++)
                        {
                            int other = Mathf.Max(Mathf.Abs(i - i0), Mathf.Abs(j - j0)) == ring ? grid[i * Count + j] : -1;
                            if (other >= 0 && Clear(p, nodes[other]))
                            {
                                Link(door, other);
                                made++;
                            }
                        }
                    }
                }
            }

            List<Vector3> spots = new List<Vector3>(LootSpots);
            spots.AddRange(Shops);
            foreach (Vector3 spot in spots)
            {
                int n = Nearest(spot);
                if (!World.Overlaps(spot + Vector3.up * 0.05f, 1.8f) && Mathf.Abs(nodes[n].y - spot.y) < 1.2f && Clear(nodes[n], spot))
                {
                    int here = NewNode(spot);
                    Link(n, here);
                    Remember(here);
                }
            }
        }
    }
}
