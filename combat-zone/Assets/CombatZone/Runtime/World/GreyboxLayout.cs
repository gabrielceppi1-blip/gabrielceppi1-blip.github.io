using UnityEngine;

namespace CombatZone
{
    public enum GreyboxColor
    {
        Sand,
        Concrete,
        Dark,
        Orange,
        Turquoise
    }

    public struct GreyboxBox
    {
        public string Name;
        public Vector3 Center;
        public Vector3 Size;
        public GreyboxColor Color;
        public float SlopeX;

        public GreyboxBox(string name, Vector3 center, Vector3 size, GreyboxColor color, float slopeX = 0f)
        {
            Name = name;
            Center = center;
            Size = size;
            Color = color;
            SlopeX = slopeX;
        }
    }

    public struct TargetSpot
    {
        public Vector3 Position;
        public float Travel;

        public TargetSpot(Vector3 position, float travel)
        {
            Position = position;
            Travel = travel;
        }
    }

    /// <summary>
    /// "Cour des Citernes", the step 1 test map, described as data.
    /// The scene builder and the automated tests both read it.
    /// </summary>
    public static class GreyboxLayout
    {
        public static readonly Vector3 Spawn = new Vector3(0f, 0.05f, -34f);
        public static readonly Vector3 ZiplineStart = new Vector3(-12f, 8.6f, -5f);
        public static readonly Vector3 ZiplineEnd = new Vector3(13f, 5.1f, 15f);

        public static readonly GreyboxBox[] Boxes =
        {
            new GreyboxBox("Sol", new Vector3(0f, -0.5f, 0f), new Vector3(52f, 1f, 84f), GreyboxColor.Sand),
            new GreyboxBox("Mur Ouest", new Vector3(-25f, 4f, 0f), new Vector3(2f, 8f, 84f), GreyboxColor.Concrete),
            new GreyboxBox("Mur Est", new Vector3(25f, 4f, 0f), new Vector3(2f, 8f, 84f), GreyboxColor.Concrete),
            new GreyboxBox("Mur Sud", new Vector3(0f, 4f, -41f), new Vector3(48f, 8f, 2f), GreyboxColor.Concrete),
            new GreyboxBox("Mur Nord", new Vector3(0f, 4f, 41f), new Vector3(48f, 8f, 2f), GreyboxColor.Concrete),

            // Slide gate: 1.25 m of clearance.
            new GreyboxBox("Portique gauche", new Vector3(-3f, 1.5f, -22f), new Vector3(2f, 3f, 1.2f), GreyboxColor.Dark),
            new GreyboxBox("Portique droit", new Vector3(3f, 1.5f, -22f), new Vector3(2f, 3f, 1.2f), GreyboxColor.Dark),
            new GreyboxBox("Linteau glissade", new Vector3(0f, 2.125f, -22f), new Vector3(4f, 1.75f, 1.2f), GreyboxColor.Orange),

            // Climbing route.
            new GreyboxBox("Bloc 1 m", new Vector3(-12f, 0.5f, -24f), new Vector3(4f, 1f, 4f), GreyboxColor.Concrete),
            new GreyboxBox("Bloc 2,2 m", new Vector3(-12f, 1.1f, -19f), new Vector3(4f, 2.2f, 4f), GreyboxColor.Orange),
            new GreyboxBox("Bloc 3,4 m", new Vector3(-12f, 1.7f, -14f), new Vector3(4f, 3.4f, 4f), GreyboxColor.Concrete),
            new GreyboxBox("Citerne haute", new Vector3(-12f, 3f, -7f), new Vector3(6f, 6f, 6f), GreyboxColor.Dark),

            // Zipline landing.
            new GreyboxBox("Plateforme arrivee", new Vector3(14f, 1.25f, 16f), new Vector3(8f, 2.5f, 8f), GreyboxColor.Turquoise),

            // Slope for long slides: rises from z=-28 to z=-14.
            new GreyboxBox("Rampe", new Vector3(14f, 1.7596f, -20.9313f), new Vector3(6f, 0.5f, 14.5602f), GreyboxColor.Sand, -15.9454f),
            new GreyboxBox("Haut de rampe", new Vector3(14f, 2f, -10f), new Vector3(8f, 4f, 8f), GreyboxColor.Concrete),

            // Cover and firing line.
            new GreyboxBox("Muret de tir", new Vector3(-8f, 0.55f, 8f), new Vector3(10f, 1.1f, 0.6f), GreyboxColor.Orange),
            new GreyboxBox("Couvert A", new Vector3(3f, 0.75f, -4f), new Vector3(3f, 1.5f, 3f), GreyboxColor.Dark),
            new GreyboxBox("Couvert B", new Vector3(1f, 1f, 22f), new Vector3(2f, 2f, 5f), GreyboxColor.Dark)
        };

        // The firing line is at z = 8: targets are 10, 18, 23 and 28 m away.
        public static readonly TargetSpot[] Targets =
        {
            new TargetSpot(new Vector3(-4f, 0f, 18f), 0f),
            new TargetSpot(new Vector3(-8f, 0f, 26f), 0f),
            new TargetSpot(new Vector3(-10f, 0f, 31f), 5f),
            new TargetSpot(new Vector3(-14f, 0f, 36f), 0f)
        };
    }
}
