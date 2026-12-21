using UnityEngine;

namespace CombatZone
{
    /// <summary>
    /// Pooled tracers and impacts: nothing is created or destroyed while shooting.
    /// Sounds are synthesised at start-up, as placeholders until step 7.
    /// </summary>
    public class ShotEffects : MonoBehaviour
    {
        private const int PoolSize = 24;
        private const float TracerTime = 0.05f;
        private const float ImpactTime = 1.5f;
        private const int SampleRate = 44100;
        private const float HearingDistance = 70f;

        public Material TracerMaterial;
        public Material ImpactMaterial;

        private readonly LineRenderer[] tracers = new LineRenderer[PoolSize];
        private readonly Transform[] impacts = new Transform[PoolSize];
        private readonly float[] tracerEnd = new float[PoolSize];
        private readonly float[] impactEnd = new float[PoolSize];
        private int next;

        private AudioSource source;
        private AudioClip shotClip;
        private AudioClip hitClip;
        private AudioClip criticalClip;
        private AudioClip reloadClip;

        private void Awake()
        {
            for (int i = 0; i < PoolSize; i++)
            {
                tracers[i] = CreateTracer();
                impacts[i] = CreateImpact();
            }

            source = gameObject.AddComponent<AudioSource>();
            source.playOnAwake = false;
            source.spatialBlend = 0f;
            shotClip = Synthesise("Shot", 0.16f, 95f, 0.75f, 30f);
            hitClip = Synthesise("Hit", 0.05f, 900f, 0.1f, 70f);
            criticalClip = Synthesise("Critical", 0.09f, 1500f, 0f, 45f);
            reloadClip = Synthesise("Reload", 0.05f, 320f, 0.5f, 90f);
        }

        public void PlayShot(Vector3 from, Vector3 to, bool impact, bool local)
        {
            tracers[next].SetPosition(0, from);
            tracers[next].SetPosition(1, to);
            tracers[next].enabled = true;
            tracerEnd[next] = Time.time + TracerTime;

            if (impact)
            {
                impacts[next].position = to;
                impacts[next].gameObject.SetActive(true);
                impactEnd[next] = Time.time + ImpactTime;
            }

            next = (next + 1) % PoolSize;
            source.PlayOneShot(shotClip, local ? 0.5f : 0.4f * Closeness(from));
        }

        private static float Closeness(Vector3 position)
        {
            Camera view = Camera.main;
            float distance = view != null ? (view.transform.position - position).magnitude : 0f;
            float closeness = Mathf.Clamp01(1f - distance / HearingDistance);
            return closeness * closeness;
        }

        public void PlayHit(bool critical)
        {
            source.PlayOneShot(critical ? criticalClip : hitClip, 0.6f);
        }

        public void PlayReload()
        {
            source.PlayOneShot(reloadClip, 0.6f);
        }

        private void Update()
        {
            for (int i = 0; i < PoolSize; i++)
            {
                if (tracers[i].enabled && Time.time >= tracerEnd[i])
                {
                    tracers[i].enabled = false;
                }

                if (impacts[i].gameObject.activeSelf && Time.time >= impactEnd[i])
                {
                    impacts[i].gameObject.SetActive(false);
                }
            }
        }

        private LineRenderer CreateTracer()
        {
            GameObject go = new GameObject("Tracer");
            go.transform.SetParent(transform, false);
            LineRenderer line = go.AddComponent<LineRenderer>();
            line.sharedMaterial = TracerMaterial;
            line.positionCount = 2;
            line.startWidth = 0.015f;
            line.endWidth = 0.03f;
            line.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
            line.enabled = false;
            return line;
        }

        private Transform CreateImpact()
        {
            GameObject go = GameObject.CreatePrimitive(PrimitiveType.Cube);
            go.name = "Impact";
            // Immediate, so that the collider cannot stop a shot during the first frame.
            DestroyImmediate(go.GetComponent<Collider>());
            go.transform.SetParent(transform, false);
            go.transform.localScale = Vector3.one * 0.07f;
            go.GetComponent<Renderer>().sharedMaterial = ImpactMaterial;
            go.SetActive(false);
            return go.transform;
        }

        private static AudioClip Synthesise(string clipName, float length, float frequency, float noise, float decay)
        {
            int count = (int)(length * SampleRate);
            float[] samples = new float[count];
            System.Random random = new System.Random(71);

            for (int i = 0; i < count; i++)
            {
                float t = i / (float)SampleRate;
                float tone = Mathf.Sin(2f * Mathf.PI * frequency * t);
                float hiss = (float)random.NextDouble() * 2f - 1f;
                samples[i] = Mathf.Lerp(tone, hiss, noise) * Mathf.Exp(-decay * t);
            }

            AudioClip clip = AudioClip.Create(clipName, count, 1, SampleRate, false);
            clip.SetData(samples, 0);
            return clip;
        }
    }
}
