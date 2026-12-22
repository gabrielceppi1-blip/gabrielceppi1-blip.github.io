using UnityEngine;
using UnityEngine.InputSystem;

namespace CombatZone
{
    /// <summary>Battle royale test display: drop choice, map, zone timer, items, teams and feed.</summary>
    public class SignalHud : MonoBehaviour
    {
        private static readonly Color Turquoise = new Color(0.15f, 0.9f, 0.82f);
        private static readonly Color Orange = new Color(1f, 0.48f, 0.17f);
        private static readonly string[] RarityNames = { "courant", "rare", "signal" };

        public SignalDirector Director;
        public PlayerController Player;

        private GUIStyle left;
        private GUIStyle right;
        private GUIStyle center;

        private static float Width
        {
            get { return Screen.width * 1080f / Screen.height; }
        }

        // The map is a square in the middle of a 1080-line screen.
        private static Rect MapRect
        {
            get { return new Rect(Width * 0.5f - 400f, 150f, 800f, 800f); }
        }

        private static Rect LaunchRect
        {
            get { return new Rect(Width * 0.5f - 180f, 970f, 360f, 70f); }
        }

        private void Awake()
        {
            useGUILayout = false;
        }

        private void Update()
        {
            Pointer pointer = Pointer.current;
            if (!Director.Choosing || Player.Paused || pointer == null || !pointer.press.wasPressedThisFrame)
            {
                return;
            }

            Vector2 pixel = pointer.position.ReadValue();
            float scale = 1080f / Screen.height;
            Vector2 p = new Vector2(pixel.x * scale, 1080f - pixel.y * scale);
            Rect map = MapRect;
            if (map.Contains(p))
            {
                float size = SignalMap.HalfSize * 2f;
                Director.ChooseDrop(new Vector3(((p.x - map.x) / map.width - 0.5f) * size, 0f, (0.5f - (p.y - map.y) / map.height) * size));
            }
            else if (LaunchRect.Contains(p))
            {
                Director.LaunchNow();
            }
        }

        private void OnGUI()
        {
            if (Event.current.type != EventType.Repaint)
            {
                return;
            }

            if (left == null)
            {
                left = new GUIStyle(GUI.skin.label) { fontSize = 24 };
                left.normal.textColor = Color.white;
                right = new GUIStyle(left) { alignment = TextAnchor.UpperRight };
                center = new GUIStyle(left) { alignment = TextAnchor.MiddleCenter, fontSize = 30 };
            }

            float scale = Screen.height / 1080f;
            GUI.matrix = Matrix4x4.Scale(new Vector3(scale, scale, 1f));
            SignalMatch rules = Director.Rules;
            int me = System.Array.IndexOf(Director.Actors, Player.Actor);
            SignalPlayer mine = rules.Players[me];

            if (Director.Choosing)
            {
                DrawMap(rules, mine, true);
                Text(new Rect(0f, 60f, Width, 70f), "CHOISIS TON POINT DE CHUTE : " + Mathf.CeilToInt(Director.DropLeft), center, Color.white);
                Box(LaunchRect, new Color(0f, 0f, 0f, 0.8f));
                Text(LaunchRect, "LANCER LA CAPSULE", center, Orange);
                return;
            }

            DrawZone(rules, mine);
            DrawTeams(rules, mine);
            DrawItems(rules, mine);
            DrawFeed();

            if (Player.MapHeld)
            {
                DrawMap(rules, mine, false);
            }

            if (rules.Over)
            {
                string result = rules.Winner == mine.Team ? "DERNIER SIGNAL : VICTOIRE" : "DÉFAITE";
                Text(new Rect(0f, 260f, Width, 120f), result + "\nNouvelle partie dans " + Mathf.CeilToInt(Director.RestartLeft), center, Orange);
            }
            else if (!mine.Alive)
            {
                string wait = rules.CanReturn(mine) ? "Tes alliés peuvent te ramener avec une antenne" : "Tu ne peux plus revenir";
                Text(new Rect(0f, 260f, Width, 120f), "ÉLIMINÉ\n" + wait, center, Color.white);
            }
        }

        private void DrawZone(SignalMatch rules, SignalPlayer mine)
        {
            StormCircle now = rules.Storm.At(rules.Time, out StormCircle next, out float wait, out _);
            string text = rules.FinalLit ? FinalText(rules)
                : wait > 0f ? "La tempête bouge dans " + Mathf.CeilToInt(wait) + " s" : "La tempête avance";
            Text(new Rect(Width * 0.5f - 400f, 20f, 800f, 40f), text, center, Color.white);

            if (!mine.Alive)
            {
                return;
            }

            if (!now.Contains(mine.Position))
            {
                Text(new Rect(Width * 0.5f - 400f, 62f, 800f, 40f), "TU ES DANS LA TEMPÊTE", center, Orange);
            }
            else if (!next.Contains(mine.Position))
            {
                int metres = Mathf.RoundToInt(SignalMap.Flat(mine.Position - next.Center) - next.Radius);
                Text(new Rect(Width * 0.5f - 400f, 62f, 800f, 40f), "Prochaine zone à " + metres + " m", center, Turquoise);
            }
        }

        private static string FinalText(SignalMatch rules)
        {
            string text = "DERNIÈRE ANTENNE : tiens-la 45 s";
            return rules.FinalTeam < 0 ? text : text + "   (équipe " + (rules.FinalTeam + 1) + " : " + Mathf.FloorToInt(rules.FinalProgress) + " s)";
        }

        private void DrawTeams(SignalMatch rules, SignalPlayer mine)
        {
            int alive = 0;
            float y = 140f;
            for (int i = 0; i < rules.Players.Count; i++)
            {
                SignalPlayer p = rules.Players[i];
                alive += p.Alive ? 1 : 0;
                if (p.Team == mine.Team)
                {
                    string status = p.Alive ? Mathf.CeilToInt(Director.Actors[i].Health) + " PV" : rules.CanReturn(p) ? "à ramener" : "éliminé";
                    Text(new Rect(30f, y, 600f, 34f), MatchDirector.NameOf(Director.Actors[i]) + " : " + status, left, p.Alive ? Turquoise : Orange);
                    y += 34f;
                }
            }

            Text(new Rect(30f, 100f, 600f, 34f), "Survivants : " + alive, left, Color.white);
        }

        private void DrawItems(SignalMatch rules, SignalPlayer mine)
        {
            if (!mine.Alive)
            {
                return;
            }

            float x = Width - 630f;
            Text(new Rect(x, 890f, 600f, 34f), "Plaques : " + Mathf.CeilToInt(Player.Actor.Armor) + "    Arme : " + RarityNames[(int)mine.Weapon], right, Color.white);
            Text(new Rect(x, 855f, 600f, 34f), "[H] Soins : " + mine.Heals + "    [G] Impulsion : " + mine.Gadgets, right, Color.white);

            if (mine.HealProgress > 0f)
            {
                Text(new Rect(0f, 640f, Width, 40f), "Soin en cours…", center, Turquoise);
            }

            foreach (Antenna antenna in rules.Antennas)
            {
                if (rules.HasReturnable(mine.Team) && (antenna.Position - mine.Position).magnitude < 3f)
                {
                    string text = antenna.Progress > 0f ? "Antenne : " + antenna.Progress.ToString("0") + " / 6 s" : "Maintiens E pour ramener tes alliés";
                    Text(new Rect(0f, 680f, Width, 40f), text, center, Orange);
                }
            }
        }

        private void DrawFeed()
        {
            float y = 24f;
            foreach (SignalDirector.FeedLine line in Director.Feed)
            {
                if (Time.time - line.Time < 7f)
                {
                    Text(new Rect(Width - 730f, y, 700f, 34f), line.Text, right, Color.white);
                    y += 34f;
                }
            }
        }

        // ---------- Map ----------

        private void DrawMap(SignalMatch rules, SignalPlayer mine, bool choosing)
        {
            Rect map = MapRect;
            Box(map, new Color(0.2f, 0.11f, 0.07f, 0.95f));

            foreach (District district in SignalMap.Districts)
            {
                Vector2 p = ToMap(district.Center);
                float r = district.Radius / (SignalMap.HalfSize * 2f) * map.width;
                Box(new Rect(p.x - r, p.y - r, r * 2f, r * 2f), new Color(0.75f, 0.35f, 0.15f, 0.35f));
                Text(new Rect(p.x - 150f, p.y - 45f, 300f, 34f), district.Name, center, Color.white);
            }

            foreach (Antenna antenna in rules.Antennas)
            {
                Dot(antenna.Position, 10f, antenna.Team >= 0 ? Orange : Turquoise);
            }

            StormCircle now = rules.Storm.At(rules.Time, out StormCircle next, out _, out _);
            Circle(next, Color.white);
            Circle(now, Orange);

            if (choosing)
            {
                Dot(Director.Drops[mine.Team], 22f, Color.white);
                return;
            }

            for (int i = 0; i < rules.Players.Count; i++)
            {
                if (rules.Players[i].Team == mine.Team && rules.Players[i].Alive)
                {
                    Dot(rules.Players[i].Position, rules.Players[i] == mine ? 16f : 11f, rules.Players[i] == mine ? Color.white : Turquoise);
                }
            }
        }

        private static Vector2 ToMap(Vector3 point)
        {
            Rect map = MapRect;
            float size = SignalMap.HalfSize * 2f;
            return new Vector2(map.x + (point.x / size + 0.5f) * map.width, map.y + (0.5f - point.z / size) * map.height);
        }

        private static void Circle(in StormCircle circle, Color color)
        {
            Rect map = MapRect;
            for (int i = 0; i < 90; i++)
            {
                float a = i * Mathf.PI / 45f;
                Vector2 p = ToMap(circle.Center + new Vector3(Mathf.Cos(a), 0f, Mathf.Sin(a)) * circle.Radius);
                if (map.Contains(p))
                {
                    Box(new Rect(p.x - 2f, p.y - 2f, 4f, 4f), color);
                }
            }
        }

        private static void Dot(Vector3 point, float size, Color color)
        {
            Vector2 p = ToMap(point);
            Box(new Rect(p.x - size * 0.5f, p.y - size * 0.5f, size, size), color);
        }

        private static void Box(Rect rect, Color color)
        {
            GUI.color = color;
            GUI.DrawTexture(rect, Texture2D.whiteTexture);
            GUI.color = Color.white;
        }

        private static void Text(Rect rect, string text, GUIStyle style, Color color)
        {
            GUI.color = color;
            GUI.Label(rect, text, style);
            GUI.color = Color.white;
        }
    }
}
