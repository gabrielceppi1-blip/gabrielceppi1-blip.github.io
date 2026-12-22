using System.Collections.Generic;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace CombatZone
{
    /// <summary>Runs an offline battle royale: drop, rules, storm, returns, end.</summary>
    public class SignalDirector : BattleDirector
    {
        private const float DropHeight = 130f;
        private const float RestartTime = 12f;
        private const int RingPoints = 96;

        public struct FeedLine
        {
            public string Text;
            public float Time;
        }

        public SignalConfig Config;
        public PlayerController Player;
        // One pod per team, moved with the first member during the drop.
        public Transform[] Pods;
        public Transform[] LootModels;
        public LineRenderer[] Rings;
        public LineRenderer[] Beams;
        public LineRenderer FinalBeam;
        public Material NeutralBeam;
        public Material ActiveBeam;

        private readonly List<FeedLine> feed = new List<FeedLine>();
        private readonly List<string> news = new List<string>();
        private readonly Vector3[] ring = new Vector3[RingPoints];
        private WeaponStats[] weaponTiers;
        private float dropLeft;
        private int seed;
        private float podsUntil;
        private float restartLeft = RestartTime;

        public SignalMap Map { get; private set; }
        public SignalMatch Rules { get; private set; }
        public Vector3[] Drops { get; private set; }
        public bool Choosing { get; private set; }

        public float DropLeft
        {
            get { return dropLeft; }
        }

        public float RestartLeft
        {
            get { return restartLeft; }
        }

        public IReadOnlyList<FeedLine> Feed
        {
            get { return feed; }
        }

        private void Awake()
        {
            EnsureMap();
            seed = System.Environment.TickCount;
            int[] teams = new int[Actors.Length];
            int teamCount = 0;
            for (int i = 0; i < Actors.Length; i++)
            {
                teams[i] = Actors[i].Team;
                teamCount = Mathf.Max(teamCount, teams[i] + 1);
                Actors[i].Eliminated += OnEliminated;
            }

            Rules = new SignalMatch(Config.Settings, Map, teams, seed);
            Drops = new Vector3[teamCount];
            System.Random random = new System.Random(seed);
            for (int i = 0; i < teamCount; i++)
            {
                Drops[i] = Map.Node(Map.Nearest(SignalMap.Districts[random.Next(SignalMap.Districts.Length)].Center));
            }

            dropLeft = Config.DropChoiceTime;
            Choosing = true;
        }

        private void Start()
        {
            WeaponStats basic = Player.GetComponent<CombatActor>().Weapon.Data.Stats;
            weaponTiers = new[] { basic, basic.ForRarity(1), basic.ForRarity(2) };
            Player.SetMenuOpen(true);
            PlaceLootModels();
        }

        private void OnDestroy()
        {
            foreach (CombatActor actor in Actors)
            {
                if (actor != null)
                {
                    actor.Eliminated -= OnEliminated;
                }
            }
        }

        private void EnsureMap()
        {
            if (Map == null)
            {
                Map = new SignalMap(Config.MapSeed);
            }
        }

        public override INavMap CreateNavMap()
        {
            // Bots may wake up before this object.
            EnsureMap();
            return Map;
        }

        public override void Guide(CombatActor actor, BotBrain brain)
        {
            brain.SetObjective(Rules.ObjectiveFor(System.Array.IndexOf(Actors, actor)));
        }

        public override PlayerButtons ExtraButtons(CombatActor actor, bool inFight)
        {
            return Rules.ButtonsFor(System.Array.IndexOf(Actors, actor), inFight);
        }

        /// <summary>The player picks a crossroads on the map.</summary>
        public void ChooseDrop(Vector3 point)
        {
            Drops[Player.Actor.Team] = Map.Node(Map.Nearest(point));
        }

        public void LaunchNow()
        {
            dropLeft = Mathf.Min(dropLeft, 0.5f);
        }

        private void FixedUpdate()
        {
            float dt = CombatActor.TickTime;
            if (Choosing)
            {
                dropLeft -= dt;
                if (dropLeft <= 0f)
                {
                    Launch();
                }

                return;
            }

            if (Rules.Over)
            {
                restartLeft -= dt;
                if (restartLeft <= 0f)
                {
                    SceneManager.LoadScene(SceneManager.GetActiveScene().buildIndex);
                }

                return;
            }

            ReadActors();
            Rules.Step(dt);
            ApplyRules();

            if (Rules.Over)
            {
                foreach (CombatActor actor in Actors)
                {
                    actor.Frozen = true;
                }
            }
        }

        private void Launch()
        {
            Choosing = false;
            SignalMatch.SpreadDrops(Drops, Map, seed);
            Player.SetMenuOpen(false);
            podsUntil = Time.time + 12f;
            int[] seat = new int[Drops.Length];
            foreach (CombatActor actor in Actors)
            {
                int i = seat[actor.Team]++;
                Vector3 offset = new Vector3(i % 2 * 2f - 1f, DropHeight, i / 2 * 2f - 1f);
                actor.Spawn(Drops[actor.Team] + offset, 0f);
            }
        }

        private void ReadActors()
        {
            for (int i = 0; i < Actors.Length; i++)
            {
                SignalPlayer p = Rules.Players[i];
                p.Position = Actors[i].Motor.Position;
                p.Health = Actors[i].Health;
                p.Armor = Actors[i].Armor;
                p.Buttons = Actors[i].LastButtons;
            }
        }

        private void ApplyRules()
        {
            for (int i = 0; i < Actors.Length; i++)
            {
                SignalPlayer p = Rules.Players[i];
                CombatActor actor = Actors[i];
                if (p.ComesBack)
                {
                    actor.Spawn(p.ComeBackPoint, 0f);
                }

                if (!actor.Alive)
                {
                    continue;
                }

                actor.Weapon.SetStats(weaponTiers[(int)p.Weapon]);
                actor.Restore(p.GainedHealth, p.GainedArmor);
                if (p.GadgetFired)
                {
                    actor.Boost();
                }

                if (p.StormDamage > 0f)
                {
                    actor.TakeStormDamage(p.StormDamage);
                }
            }
        }

        private void OnEliminated(CombatActor victim, DamageInfo info)
        {
            Rules.Eliminate(Rules.Players[System.Array.IndexOf(Actors, victim)]);
            string name = MatchDirector.NameOf(victim);
            Say(info.Attacker != null ? MatchDirector.NameOf(info.Attacker) + "  >>  " + name : name + " est perdu dans la tempête");
        }

        private void Say(string text)
        {
            if (feed.Count == 6)
            {
                feed.RemoveAt(0);
            }

            feed.Add(new FeedLine { Text = text, Time = Time.time });
        }

        // ---------- Visuals ----------

        private void PlaceLootModels()
        {
            for (int i = 0; i < LootModels.Length; i++)
            {
                LootModels[i].gameObject.SetActive(false);
            }
        }

        private void Update()
        {
            news.Clear();
            if (Rules.TakeNews(news))
            {
                foreach (string text in news)
                {
                    Say(text);
                }
            }

            DrawStorm();
            DrawPods();
            DrawLoot();

            for (int i = 0; i < Beams.Length; i++)
            {
                Beams[i].sharedMaterial = Rules.Antennas[i].Team >= 0 ? ActiveBeam : NeutralBeam;
                Beams[i].enabled = !Rules.FinalLit;
            }

            FinalBeam.enabled = Rules.FinalLit;
            if (Rules.FinalLit)
            {
                FinalBeam.SetPosition(0, Rules.Storm.FinalPoint);
                FinalBeam.SetPosition(1, Rules.Storm.FinalPoint + Vector3.up * 200f);
            }
        }

        private void DrawStorm()
        {
            StormCircle circle = Rules.Storm.At(Rules.Time, out _, out _, out _);
            for (int r = 0; r < Rings.Length; r++)
            {
                for (int i = 0; i < RingPoints; i++)
                {
                    float a = i * Mathf.PI * 2f / RingPoints;
                    ring[i] = circle.Center + new Vector3(Mathf.Cos(a) * circle.Radius, 4f + r * 14f, Mathf.Sin(a) * circle.Radius);
                }

                Rings[r].SetPositions(ring);
            }

            // Inside the storm, the sand hides everything beyond a few metres.
            bool outside = !Choosing && !circle.Contains(Player.View.transform.position);
            float end = Mathf.MoveTowards(RenderSettings.fogEndDistance, outside ? 45f : 420f, Time.deltaTime * 300f);
            RenderSettings.fogEndDistance = end;
            RenderSettings.fogStartDistance = end * 0.15f;
        }

        private void DrawPods()
        {
            bool visible = !Choosing && Time.time < podsUntil;
            int team = -1;
            foreach (CombatActor actor in Actors)
            {
                // Actors are sorted by team: the first of each team carries the pod.
                if (actor.Team == team)
                {
                    continue;
                }

                team = actor.Team;
                Pods[team].gameObject.SetActive(visible);
                if (visible)
                {
                    float y = Mathf.Max(1.2f, actor.Motor.Position.y - 1.6f);
                    Pods[team].position = new Vector3(Drops[team].x, y, Drops[team].z);
                }
            }
        }

        /// <summary>A few models are shared by all the items: only the nearest ones are shown.</summary>
        private void DrawLoot()
        {
            Vector3 eye = Player.View.transform.position;
            int used = 0;
            foreach (LootItem item in Rules.Loot)
            {
                if (item.Taken || used == LootModels.Length || (item.Position - eye).sqrMagnitude > 140f * 140f)
                {
                    continue;
                }

                Transform model = LootModels[used++];
                model.gameObject.SetActive(true);
                model.position = item.Position + Vector3.up * (0.7f + 0.1f * Mathf.Sin(Time.time * 2f));
                model.rotation = Quaternion.Euler(0f, Time.time * 60f, 0f);
                model.localScale = Vector3.one * (0.35f + 0.12f * (int)item.Rarity);
            }

            for (int i = used; i < LootModels.Length; i++)
            {
                LootModels[i].gameObject.SetActive(false);
            }
        }
    }
}
