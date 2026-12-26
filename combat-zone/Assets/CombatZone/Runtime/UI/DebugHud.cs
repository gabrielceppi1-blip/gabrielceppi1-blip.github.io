using UnityEngine;

namespace CombatZone
{
    /// <summary>
    /// Test display. It only runs when drawing, without layout, to stay light on phones.
    /// The final interface comes in step 7.
    /// </summary>
    public class DebugHud : MonoBehaviour
    {
        private const string Help =
            "ZQSD : bouger    Maj : sprint    Espace : saut / escalade (maintenir)\n" +
            "C ou Ctrl : glissade    E : tyrolienne    Clic gauche : tir    Clic droit : viser\n" +
            "R : recharger    Échap : pause    ";

        private static readonly Color Turquoise = new Color(0.15f, 0.9f, 0.82f);
        private static readonly Color Orange = new Color(1f, 0.48f, 0.17f);

        public PlayerController Player;
        // Empty in the training scene.
        public MatchDirector Match;

        private GUIStyle left;
        private GUIStyle right;
        private GUIStyle center;
        private GUIStyle small;
        private float smoothedFrame = 1f / 60f;

        private void Update()
        {
            smoothedFrame = Mathf.Lerp(smoothedFrame, Time.unscaledDeltaTime, 0.05f);
        }

        private void Awake()
        {
            useGUILayout = false;
        }

        private void OnGUI()
        {
            if (Event.current.type != EventType.Repaint)
            {
                return;
            }

            CreateStyles();
            float scale = Screen.height / 1080f;
            GUI.matrix = Matrix4x4.Scale(new Vector3(scale, scale, 1f));
            float width = Screen.width / scale;

            CombatActor actor = Player.Actor;
            MotorState motor = actor.Motor;
            WeaponState weapon = actor.Weapon.State;

            GUI.Label(new Rect(30f, 24f, 700f, 40f), "Vitesse : " + motor.HorizontalSpeed.ToString("0.0") + " m/s    " + ModeName(motor.Mode), left);
            GUI.Label(new Rect(30f, 60f, 700f, 40f), "Images/s : " + Mathf.RoundToInt(1f / smoothedFrame), left);
            if (Player.Training != null)
            {
                GUI.Label(new Rect(30f, 96f, 700f, 40f), "Cibles couchées : " + TrainingTarget.Knockouts, left);
            }

            if (Player.Touch == null || !Player.Touch.Active)
            {
                GUI.Label(new Rect(30f, 940f, 1200f, 120f), Help + (Player.Training != null ? "T : revenir au départ" : Match != null ? "Tab : tableau des scores" : "M : carte    H : soin    G : impulsion"), left);
            }

            string ammo = weapon.Reloading ? "RECHARGEMENT" : weapon.Ammo + " / " + actor.Weapon.Stats.MagazineSize;
            GUI.Label(new Rect(width - 630f, 930f, 600f, 40f), "Vie : " + Mathf.CeilToInt(actor.Health), right);
            GUI.Label(new Rect(width - 630f, 970f, 600f, 40f), actor.Weapon.Stats.DisplayName, right);
            GUI.Label(new Rect(width - 630f, 1010f, 600f, 40f), ammo, right);

            if (Match != null)
            {
                DrawMatch(width, scale, actor);
            }

            if (Player.Paused)
            {
                GUI.Label(new Rect(0f, 480f, width, 60f), "PAUSE : Échap pour reprendre", center);
                return;
            }

            if (actor.Alive)
            {
                DrawCrosshair(width * 0.5f, 540f, actor.Weapon);
            }
        }

        private void DrawCrosshair(float x, float y, PlayerWeapon weapon)
        {
            // Spread angle converted to pixels on the 1080-line reference screen.
            float halfView = Player.View.fieldOfView * 0.5f * Mathf.Deg2Rad;
            float gap = 3f + 540f * Mathf.Tan(weapon.CurrentSpread * Mathf.Deg2Rad) / Mathf.Tan(halfView);

            if (weapon.State.AimBlend < 0.9f)
            {
                Bar(x - gap - 12f, y - 1f, 12f, 2f, Turquoise);
                Bar(x + gap, y - 1f, 12f, 2f, Turquoise);
                Bar(x - 1f, y - gap - 12f, 2f, 12f, Turquoise);
                Bar(x - 1f, y + gap, 2f, 12f, Turquoise);
            }

            Bar(x - 1.5f, y - 1.5f, 3f, 3f, Turquoise);

            if (Time.time - weapon.LastHitTime < 0.12f)
            {
                float size = weapon.LastHitCritical ? 12f : 8f;
                Color color = weapon.LastHitCritical ? Orange : Color.white;
                Bar(x - 22f, y - 22f, size, size, color);
                Bar(x + 22f - size, y - 22f, size, size, color);
                Bar(x - 22f, y + 22f - size, size, size, color);
                Bar(x + 22f - size, y + 22f - size, size, size, color);
            }
        }

        // ---------- Match ----------

        private void DrawMatch(float width, float scale, CombatActor actor)
        {
            MatchState state = Match.State;
            float middle = width * 0.5f;
            int seconds = Mathf.Max(0, Mathf.CeilToInt(state.TimeLeft));
            string clock = state.Phase == MatchPhase.Playing ? seconds / 60 + ":" + (seconds % 60).ToString("00") : "--";

            Label(new Rect(middle - 400f, 20f, 270f, 50f), "ALLIÉS  " + state.ScoreA, center, Turquoise);
            Label(new Rect(middle - 100f, 20f, 200f, 50f), clock, center, Color.white);
            Label(new Rect(middle + 130f, 20f, 270f, 50f), state.ScoreB + "  RIVAUX", center, Orange);
            Label(new Rect(middle - 300f, 66f, 600f, 40f),
                "Manche " + state.Round + "    Manches gagnées : " + state.RoundsA + " - " + state.RoundsB, small, Color.white);

            DrawFeed(width);
            DrawAllyNames(scale, actor);

            if (Player.Paused)
            {
                return;
            }

            string message = PhaseMessage(state, seconds);
            if (message == null && !actor.Alive)
            {
                message = "ÉLIMINÉ\nRetour dans " + Mathf.Max(1, Mathf.CeilToInt(Match.FindLine(actor).RespawnLeft));
            }

            if (message != null)
            {
                Label(new Rect(0f, 250f, width, 130f), message, center, Color.white);
            }

            if (Player.ScoreboardHeld || state.Phase == MatchPhase.RoundEnd || state.Phase == MatchPhase.MatchEnd)
            {
                DrawScoreboard(middle);
            }
        }

        private static string PhaseMessage(in MatchState state, int seconds)
        {
            string winner = state.Winner == 0 ? "LES ALLIÉS GAGNENT" : state.Winner == 1 ? "LES RIVAUX GAGNENT" : "ÉGALITÉ";
            switch (state.Phase)
            {
                case MatchPhase.Countdown: return "MANCHE " + state.Round + "\n" + seconds;
                case MatchPhase.RoundEnd: return winner + " LA MANCHE";
                case MatchPhase.MatchEnd: return winner + " LE MATCH\nNouveau match dans " + seconds;
                default: return null;
            }
        }

        private void DrawFeed(float width)
        {
            float y = 24f;
            foreach (MatchDirector.FeedLine line in Match.Feed)
            {
                if (Time.time - line.Time < 6f)
                {
                    Label(new Rect(width - 730f, y, 700f, 34f), line.Text, right, line.Team == 0 ? Turquoise : Orange);
                    y += 36f;
                }
            }
        }

        private void DrawAllyNames(float scale, CombatActor me)
        {
            foreach (MatchDirector.Line line in Match.Lines)
            {
                CombatActor other = line.Actor;
                if (other == me || other.Team != me.Team || !other.Alive)
                {
                    continue;
                }

                Vector3 screen = Player.View.WorldToScreenPoint(other.Motor.Position + Vector3.up * 2.1f);
                if (screen.z > 0f)
                {
                    float x = screen.x / scale;
                    float y = (Screen.height - screen.y) / scale;
                    Label(new Rect(x - 150f, y - 30f, 300f, 30f), MatchDirector.NameOf(other), small, Turquoise);
                }
            }
        }

        private void DrawScoreboard(float middle)
        {
            Bar(middle - 380f, 400f, 760f, 80f + Match.Lines.Count * 40f, new Color(0f, 0f, 0f, 0.75f));
            Label(new Rect(middle - 350f, 415f, 400f, 40f), "Nom", left, Color.white);
            Label(new Rect(middle + 50f, 415f, 150f, 40f), "Élim.", left, Color.white);
            Label(new Rect(middle + 200f, 415f, 150f, 40f), "Défaites", left, Color.white);

            float y = 460f;
            for (int team = 0; team < 2; team++)
            {
                foreach (MatchDirector.Line line in Match.Lines)
                {
                    if (line.Actor.Team != team)
                    {
                        continue;
                    }

                    Color color = team == 0 ? Turquoise : Orange;
                    Label(new Rect(middle - 350f, y, 400f, 40f), MatchDirector.NameOf(line.Actor), left, color);
                    Label(new Rect(middle + 50f, y, 150f, 40f), line.Eliminations.ToString(), left, color);
                    Label(new Rect(middle + 200f, y, 150f, 40f), line.Defeats.ToString(), left, color);
                    y += 40f;
                }
            }
        }

        private static void Label(Rect rect, string text, GUIStyle style, Color color)
        {
            Color before = GUI.color;
            GUI.color = color;
            GUI.Label(rect, text, style);
            GUI.color = before;
        }

        private static void Bar(float x, float y, float width, float height, Color color)
        {
            Color before = GUI.color;
            GUI.color = color;
            GUI.DrawTexture(new Rect(x, y, width, height), Texture2D.whiteTexture);
            GUI.color = before;
        }

        private void CreateStyles()
        {
            if (left != null)
            {
                return;
            }

            left = new GUIStyle(GUI.skin.label) { fontSize = 24 };
            left.normal.textColor = Color.white;
            right = new GUIStyle(left) { alignment = TextAnchor.UpperRight, fontSize = 28 };
            center = new GUIStyle(left) { alignment = TextAnchor.MiddleCenter, fontSize = 40 };
            small = new GUIStyle(left) { alignment = TextAnchor.UpperCenter, fontSize = 20 };
        }

        private static string ModeName(MotorMode mode)
        {
            switch (mode)
            {
                case MotorMode.Air: return "En l'air";
                case MotorMode.Slide: return "Glissade";
                case MotorMode.Climb: return "Escalade";
                case MotorMode.Zipline: return "Tyrolienne";
                default: return "Au sol";
            }
        }
    }
}
