using UnityEngine;

namespace CombatZone
{
    /// <summary>
    /// Test display for step 1 only. IMGUI allocates memory each frame, so it will be replaced
    /// by a real interface before the mobile step.
    /// </summary>
    public class DebugHud : MonoBehaviour
    {
        private const string Help =
            "ZQSD : bouger    Maj : sprint    Espace : saut / escalade (maintenir)\n" +
            "C ou Ctrl : glissade    E : tyrolienne    Clic gauche : tir    Clic droit : viser\n" +
            "R : recharger    T : revenir au départ    Échap : pause";

        private static readonly Color Turquoise = new Color(0.15f, 0.9f, 0.82f);
        private static readonly Color Orange = new Color(1f, 0.48f, 0.17f);

        public PlayerController Player;
        public PlayerWeapon Weapon;

        private GUIStyle left;
        private GUIStyle right;
        private GUIStyle center;
        private float smoothedFrame = 1f / 60f;

        private void Update()
        {
            smoothedFrame = Mathf.Lerp(smoothedFrame, Time.unscaledDeltaTime, 0.05f);
        }

        private void OnGUI()
        {
            CreateStyles();
            float scale = Screen.height / 1080f;
            GUI.matrix = Matrix4x4.Scale(new Vector3(scale, scale, 1f));
            float width = Screen.width / scale;

            MotorState motor = Player.Motor;
            WeaponState weapon = Weapon.State;

            GUI.Label(new Rect(30f, 24f, 700f, 40f), "Vitesse : " + motor.HorizontalSpeed.ToString("0.0") + " m/s    " + ModeName(motor.Mode), left);
            GUI.Label(new Rect(30f, 60f, 700f, 40f), "Images/s : " + Mathf.RoundToInt(1f / smoothedFrame), left);
            GUI.Label(new Rect(30f, 96f, 700f, 40f), "Cibles couchées : " + TrainingTarget.Knockouts, left);
            GUI.Label(new Rect(30f, 940f, 1200f, 120f), Help, left);

            string ammo = weapon.Reloading ? "RECHARGEMENT" : weapon.Ammo + " / " + Weapon.Stats.MagazineSize;
            GUI.Label(new Rect(width - 630f, 970f, 600f, 40f), Weapon.Stats.DisplayName, right);
            GUI.Label(new Rect(width - 630f, 1010f, 600f, 40f), ammo, right);

            if (Player.Paused)
            {
                GUI.Label(new Rect(0f, 480f, width, 60f), "PAUSE : Échap pour reprendre", center);
                return;
            }

            DrawCrosshair(width * 0.5f, 540f, weapon);
        }

        private void DrawCrosshair(float x, float y, in WeaponState weapon)
        {
            // Spread angle converted to pixels on the 1080-line reference screen.
            float halfView = Player.View.fieldOfView * 0.5f * Mathf.Deg2Rad;
            float gap = 3f + 540f * Mathf.Tan(Weapon.CurrentSpread * Mathf.Deg2Rad) / Mathf.Tan(halfView);

            if (weapon.AimBlend < 0.9f)
            {
                Bar(x - gap - 12f, y - 1f, 12f, 2f, Turquoise);
                Bar(x + gap, y - 1f, 12f, 2f, Turquoise);
                Bar(x - 1f, y - gap - 12f, 2f, 12f, Turquoise);
                Bar(x - 1f, y + gap, 2f, 12f, Turquoise);
            }

            Bar(x - 1.5f, y - 1.5f, 3f, 3f, Turquoise);

            if (Time.time - Weapon.LastHitTime < 0.12f)
            {
                float size = Weapon.LastHitCritical ? 12f : 8f;
                Color color = Weapon.LastHitCritical ? Orange : Color.white;
                Bar(x - 22f, y - 22f, size, size, color);
                Bar(x + 22f - size, y - 22f, size, size, color);
                Bar(x - 22f, y + 22f - size, size, size, color);
                Bar(x + 22f - size, y + 22f - size, size, size, color);
            }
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
