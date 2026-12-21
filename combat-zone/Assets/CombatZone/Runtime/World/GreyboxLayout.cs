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

        // Extra cover for the match (step 2). The training scene keeps a clear firing range.
        public static readonly GreyboxBox[] MatchBoxes =
        {
            new GreyboxBox("Ecran ouest", new Vector3(-21f, 1.25f, 2f), new Vector3(4f, 2.5f, 1.5f), GreyboxColor.Dark),
            new GreyboxBox("Ecran est", new Vector3(14f, 1.25f, -1f), new Vector3(4f, 2.5f, 1.5f), GreyboxColor.Dark),
            new GreyboxBox("Couvert nord", new Vector3(-14f, 0.75f, 24f), new Vector3(5f, 1.5f, 2f), GreyboxColor.Concrete),
            new GreyboxBox("Conteneur", new Vector3(-6f, 1.25f, 30f), new Vector3(6f, 2.5f, 2.5f), GreyboxColor.Turquoise),
            new GreyboxBox("Muret nord", new Vector3(12f, 0.55f, 30f), new Vector3(8f, 1.1f, 0.6f), GreyboxColor.Orange)
        };

        private static readonly Vector3[] SouthSpawns =
        {
            new Vector3(0f, 0.05f, -36f), new Vector3(-5f, 0.05f, -36f), new Vector3(5f, 0.05f, -36f),
            new Vector3(-18f, 0.05f, -34f), new Vector3(19f, 0.05f, -34f)
        };

        private static readonly Vector3[] NorthSpawns =
        {
            new Vector3(0f, 0.05f, 36f), new Vector3(-5f, 0.05f, 36f), new Vector3(5f, 0.05f, 36f),
            new Vector3(-18f, 0.05f, 35f), new Vector3(19f, 0.05f, 35f)
        };

        // Points the bots walk between.
        public static readonly Vector3[] Nodes =
        {
            new Vector3(0f, 0f, -33f), new Vector3(-7f, 0f, -28f), new Vector3(7f, 0f, -28f), new Vector3(-20f, 0f, -24f), // 0-3
            new Vector3(-7f, 0f, -18f), new Vector3(7f, 0f, -16f), new Vector3(-17f, 0f, -8f), new Vector3(-6f, 0f, -6f), // 4-7
            new Vector3(7f, 0f, -3f), new Vector3(21f, 0f, -20f), new Vector3(21f, 0f, -5f), new Vector3(-17f, 0f, 6f), // 8-11
            new Vector3(0f, 0f, 6f), new Vector3(8f, 0f, 8f), new Vector3(21f, 0f, 8f), new Vector3(-17f, 0f, 16f), // 12-15
            new Vector3(-2f, 0f, 14f), new Vector3(6f, 0f, 22f), new Vector3(21f, 0f, 22f), new Vector3(-19f, 0f, 28f), // 16-19
            new Vector3(-6f, 0f, 25f), new Vector3(5f, 0f, 31f), new Vector3(-14f, 0f, 33f), new Vector3(0f, 0f, 34f), // 20-23
            new Vector3(19f, 0f, 32f), new Vector3(-12f, 1f, -24f), new Vector3(-12f, 2.2f, -19f), new Vector3(-12f, 3.4f, -12.5f), // 24-27
            new Vector3(-12f, 6f, -6f), new Vector3(14f, 2.5f, 16f), new Vector3(-12f, 0f, -29f), new Vector3(14f, 0f, -30f), // 28-31
            new Vector3(14f, 4f, -10f) // 32
        };

        public static readonly NavLink[] Links =
        {
            new NavLink(0, 1), new NavLink(0, 2), new NavLink(1, 3), new NavLink(1, 4), new NavLink(2, 5), new NavLink(2, 9),
            new NavLink(3, 6), new NavLink(4, 7), new NavLink(4, 5), new NavLink(5, 8), new NavLink(7, 12), new NavLink(8, 12),
            new NavLink(8, 13), new NavLink(8, 10), new NavLink(9, 10), new NavLink(10, 14), new NavLink(6, 11), new NavLink(11, 12),
            new NavLink(11, 15), new NavLink(12, 16), new NavLink(13, 16), new NavLink(13, 17), new NavLink(14, 18), new NavLink(15, 19),
            new NavLink(15, 16), new NavLink(15, 20), new NavLink(16, 20), new NavLink(17, 18), new NavLink(17, 21), new NavLink(19, 22),
            new NavLink(20, 21), new NavLink(21, 23), new NavLink(22, 23), new NavLink(18, 24), new NavLink(24, 23), new NavLink(1, 30),

            // Climbing route, zipline, then drops back to the ground.
            new NavLink(30, 25, NavLinkKind.Climb, false), new NavLink(25, 26, NavLinkKind.Climb, false),
            new NavLink(26, 27, NavLinkKind.Climb, false), new NavLink(27, 28, NavLinkKind.Climb, false),
            new NavLink(28, 29, NavLinkKind.Zipline, false), new NavLink(28, 7, NavLinkKind.Walk, false),
            new NavLink(29, 13, NavLinkKind.Walk, false), new NavLink(29, 17, NavLinkKind.Walk, false),

            // Slope.
            new NavLink(2, 31), new NavLink(31, 32), new NavLink(32, 8, NavLinkKind.Walk, false)
        };

        public static Vector3[] TeamSpawns(int team)
        {
            return team == 0 ? SouthSpawns : NorthSpawns;
        }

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
