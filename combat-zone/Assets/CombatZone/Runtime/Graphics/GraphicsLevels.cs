using UnityEngine;
using UnityEngine.Rendering.Universal;

namespace CombatZone
{
    /// <summary>Three graphics levels for URP, chosen from the device at first launch.</summary>
    public class GraphicsLevels : MonoBehaviour
    {
        private const string SaveKey = "combatzone.graphics";
        private const float TargetFps = 60f;

        private struct Level
        {
            public string Name;
            public float MinScale;
            public float MaxScale;
            public float ShadowDistance;
            public int Msaa;
            public float LodBias;
            public float ViewDistance;
        }

        private static readonly Level[] Levels =
        {
            new Level { Name = "BAS", MinScale = 0.5f, MaxScale = 0.75f, ShadowDistance = 0f, Msaa = 1, LodBias = 0.6f, ViewDistance = 350f },
            new Level { Name = "MOYEN", MinScale = 0.6f, MaxScale = 0.9f, ShadowDistance = 35f, Msaa = 2, LodBias = 1f, ViewDistance = 600f },
            new Level { Name = "ÉLEVÉ", MinScale = 0.75f, MaxScale = 1f, ShadowDistance = 90f, Msaa = 4, LodBias = 2f, ViewDistance = 1000f }
        };

        public Camera View;

        private UniversalRenderPipelineAsset pipeline;
        private AdaptiveScale adaptive;
        private int current;
        private float savedScale;
        private float savedShadows;
        private int savedMsaa;

        public string CurrentName
        {
            get { return Levels[current].Name; }
        }

        private void OnEnable()
        {
            Application.targetFrameRate = (int)TargetFps;
            pipeline = UniversalRenderPipeline.asset;
            if (pipeline != null)
            {
                savedScale = pipeline.renderScale;
                savedShadows = pipeline.shadowDistance;
                savedMsaa = pipeline.msaaSampleCount;
            }

            Apply(Mathf.Clamp(PlayerPrefs.GetInt(SaveKey, Guess()), 0, Levels.Length - 1));
        }

        private void OnDisable()
        {
            // In the editor these values belong to a project file: put them back.
            if (pipeline != null)
            {
                pipeline.renderScale = savedScale;
                pipeline.shadowDistance = savedShadows;
                pipeline.msaaSampleCount = savedMsaa;
            }
        }

        private void Update()
        {
            if (Time.timeScale > 0f && adaptive.AddFrame(Time.unscaledDeltaTime) && pipeline != null)
            {
                pipeline.renderScale = adaptive.Scale;
            }
        }

        public void Next()
        {
            Apply((current + 1) % Levels.Length);
            PlayerPrefs.SetInt(SaveKey, current);
            PlayerPrefs.Save();
        }

        private void Apply(int index)
        {
            current = index;
            Level level = Levels[index];
            adaptive = new AdaptiveScale(level.MinScale, level.MaxScale, TargetFps);
            QualitySettings.lodBias = level.LodBias;
            View.farClipPlane = level.ViewDistance;

            if (pipeline != null)
            {
                pipeline.renderScale = level.MaxScale;
                pipeline.shadowDistance = level.ShadowDistance;
                pipeline.msaaSampleCount = level.Msaa;
            }
        }

        private static int Guess()
        {
            if (!Application.isMobilePlatform)
            {
                return 2;
            }

            return SystemInfo.systemMemorySize < 5000 || SystemInfo.processorCount < 8 ? 0 : 1;
        }
    }
}
