using UnityEngine;
using UnityEngine.InputSystem;

namespace CombatZone
{
    /// <summary>
    /// Reads the real touch screen, draws the controls and lets the player move them from the
    /// pause screen. It does its own hit tests, because IMGUI gets no events from the Input System.
    /// </summary>
    [DefaultExecutionOrder(-50)]
    public class TouchScreen : MonoBehaviour
    {
        private const string SaveKey = "combatzone.touchlayout";
        private const int MaxPoints = 10;

        private static readonly string[] PauseLabels = { "REPRENDRE", "DÉPLACER LES BOUTONS", "REMETTRE LES BOUTONS", "GRAPHISMES" };

        public PlayerController Player;
        public GraphicsLevels Graphics;
        // For trying the layout on a computer with a touch screen.
        public bool ForceVisible;

        private readonly TouchPoint[] points = new TouchPoint[MaxPoints];
        private TouchControls controls;
        private Texture2D disc;
        private GUIStyle label;
        private bool editing;
        private int dragged = -1;

        public bool Active { get; private set; }

        public TouchControls Controls
        {
            get { return controls; }
        }

        private static float Aspect
        {
            get { return Screen.width / (float)Screen.height; }
        }

        private void Awake()
        {
            controls = new TouchControls(Load());
            disc = CreateDisc();
            useGUILayout = false;
            Active = ForceVisible || Application.isMobilePlatform;
            if (Application.isMobilePlatform)
            {
                Screen.orientation = ScreenOrientation.LandscapeLeft;
                Screen.sleepTimeout = SleepTimeout.NeverSleep;
            }
        }

        private void Update()
        {
            Touchscreen screen = Touchscreen.current;
            if (!Active || screen == null)
            {
                return;
            }

            int count = 0;
            bool tapped = false;
            Vector2 tap = Vector2.zero;
            for (int i = 0; i < screen.touches.Count && count < MaxPoints; i++)
            {
                var touch = screen.touches[i];
                if (!touch.press.isPressed)
                {
                    continue;
                }

                Vector2 pixel = touch.position.ReadValue();
                Vector2 position = new Vector2(pixel.x / Screen.height, 1f - pixel.y / Screen.height);
                points[count++] = new TouchPoint { Id = touch.touchId.ReadValue(), Position = position };
                if (touch.press.wasPressedThisFrame)
                {
                    tapped = true;
                    tap = position;
                }
            }

            if (editing)
            {
                Edit(count, tapped, tap);
            }
            else if (Player.Paused)
            {
                controls.Reset();
                if (tapped)
                {
                    TapPauseMenu(tap);
                }
            }
            else if (tapped && tap.y < 0.12f && Mathf.Abs(tap.x - Aspect * 0.5f) < 0.2f)
            {
                // The score at the top of the screen is also the pause button.
                Player.TogglePause();
            }
            else
            {
                controls.Step(points, count, Aspect);
            }
        }

        private void Edit(int count, bool tapped, Vector2 tap)
        {
            if (tapped)
            {
                dragged = TouchControls.ButtonAt(controls.Layout, tap, Aspect);
                if (dragged < 0 && PauseItemAt(tap) == 0)
                {
                    editing = false;
                    PlayerPrefs.SetString(SaveKey, JsonUtility.ToJson(controls.Layout));
                    PlayerPrefs.Save();
                    return;
                }
            }

            if (count == 0)
            {
                dragged = -1;
            }
            else if (dragged >= 0)
            {
                TouchControls.MoveButton(controls.Layout, dragged, points[0].Position, Aspect);
            }
        }

        private void TapPauseMenu(Vector2 tap)
        {
            switch (PauseItemAt(tap))
            {
                case 0:
                    Player.TogglePause();
                    break;
                case 1:
                    editing = true;
                    break;
                case 2:
                    controls.Layout = TouchLayout.Default();
                    PlayerPrefs.DeleteKey(SaveKey);
                    break;
                case 3:
                    Graphics.Next();
                    break;
            }
        }

        // Menu items: 0.7 wide and 0.09 high, stacked from the left edge.
        private static Rect PauseItem(int index)
        {
            return new Rect(0.08f, 0.36f + index * 0.11f, 0.7f, 0.09f);
        }

        private static int PauseItemAt(Vector2 position)
        {
            for (int i = 0; i < PauseLabels.Length; i++)
            {
                if (PauseItem(i).Contains(position))
                {
                    return i;
                }
            }

            return -1;
        }

        private void OnGUI()
        {
            if (!Active || Event.current.type != EventType.Repaint)
            {
                return;
            }

            if (label == null)
            {
                label = new GUIStyle(GUI.skin.label) { alignment = TextAnchor.MiddleCenter };
                label.normal.textColor = Color.white;
            }

            float h = Screen.height;
            label.fontSize = Mathf.RoundToInt(h * 0.026f);

            if (Player.Paused)
            {
                for (int i = 0; i < (editing ? 1 : PauseLabels.Length); i++)
                {
                    Rect r = PauseItem(i);
                    Rect pixels = new Rect(r.x * h, r.y * h, r.width * h, r.height * h);
                    GUI.color = new Color(0f, 0f, 0f, 0.7f);
                    GUI.DrawTexture(pixels, Texture2D.whiteTexture);
                    GUI.color = Color.white;
                    string text = editing ? "TERMINÉ" : i == 3 ? PauseLabels[i] + " : " + Graphics.CurrentName : PauseLabels[i];
                    GUI.Label(pixels, text, label);
                }
            }

            if (!Player.Paused || editing)
            {
                DrawButtons(h);
            }

            GUI.color = Color.white;
        }

        private void DrawButtons(float h)
        {
            foreach (TouchButton b in controls.Layout.Buttons)
            {
                bool held = (controls.Held & b.Action) != 0;
                GUI.color = held ? new Color(1f, 0.48f, 0.17f, 0.75f) : new Color(0.1f, 0.7f, 0.65f, 0.4f);
                float r = b.Radius * h;
                Rect rect = new Rect((Aspect - b.FromRight) * h - r, b.FromTop * h - r, r * 2f, r * 2f);
                GUI.DrawTexture(rect, disc);
                GUI.color = Color.white;
                GUI.Label(rect, b.Label, label);
            }

            if (controls.StickActive)
            {
                Vector2 o = controls.StickOrigin * h;
                Vector2 k = new Vector2(o.x + controls.Move.x * 0.12f * h, o.y - controls.Move.y * 0.12f * h);
                GUI.color = new Color(1f, 1f, 1f, 0.2f);
                GUI.DrawTexture(new Rect(o.x - 0.12f * h, o.y - 0.12f * h, 0.24f * h, 0.24f * h), disc);
                GUI.color = new Color(1f, 1f, 1f, 0.6f);
                GUI.DrawTexture(new Rect(k.x - 0.05f * h, k.y - 0.05f * h, 0.1f * h, 0.1f * h), disc);
            }
        }

        private static TouchLayout Load()
        {
            TouchLayout standard = TouchLayout.Default();
            string saved = PlayerPrefs.GetString(SaveKey, string.Empty);
            if (saved.Length == 0)
            {
                return standard;
            }

            // A layout saved by an older version may miss buttons: start again from the default.
            TouchLayout layout = JsonUtility.FromJson<TouchLayout>(saved);
            bool valid = layout != null && layout.Buttons != null && layout.Buttons.Length == standard.Buttons.Length;
            return valid ? layout : standard;
        }

        private static Texture2D CreateDisc()
        {
            const int size = 128;
            Texture2D texture = new Texture2D(size, size, TextureFormat.RGBA32, false);
            Color32[] pixels = new Color32[size * size];
            for (int i = 0; i < pixels.Length; i++)
            {
                float x = i % size - size * 0.5f + 0.5f;
                float y = i / size - size * 0.5f + 0.5f;
                float edge = Mathf.Clamp01(size * 0.5f - Mathf.Sqrt(x * x + y * y));
                pixels[i] = new Color32(255, 255, 255, (byte)(edge * 255f));
            }

            texture.SetPixels32(pixels);
            texture.Apply();
            return texture;
        }
    }
}
