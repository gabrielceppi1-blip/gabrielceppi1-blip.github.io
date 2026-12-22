using System.Collections.Generic;
using UnityEngine;

namespace CombatZone
{
    /// <summary>Links the match rules to the scene: spawns, respawns, score and event feed.</summary>
    public class MatchDirector : BattleDirector
    {
        public struct FeedLine
        {
            public string Text;
            public float Time;
            public int Team;
        }

        public class Line
        {
            public CombatActor Actor;
            public int Eliminations;
            public int Defeats;
            public float RespawnLeft;
        }

        private const int FeedSize = 5;

        public MatchConfig Config;

        private readonly List<Line> lines = new List<Line>();
        private readonly List<FeedLine> feed = new List<FeedLine>();
        private MatchState state;

        public MatchState State
        {
            get { return state; }
        }

        public IReadOnlyList<Line> Lines
        {
            get { return lines; }
        }

        public IReadOnlyList<FeedLine> Feed
        {
            get { return feed; }
        }

        private void Start()
        {
            foreach (CombatActor actor in Actors)
            {
                lines.Add(new Line { Actor = actor });
                actor.Eliminated += OnEliminated;
            }

            state = MatchState.Create(Config.Settings);
            PrepareRound();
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

        private void FixedUpdate()
        {
            switch (MatchRules.Step(ref state, Config.Settings, CombatActor.TickTime))
            {
                case MatchEvent.RoundPreparing:
                    PrepareRound();
                    break;
                case MatchEvent.RoundStarted:
                    SetFrozen(false);
                    break;
                case MatchEvent.RoundEnded:
                case MatchEvent.MatchEnded:
                    SetFrozen(true);
                    break;
            }

            if (state.Phase == MatchPhase.Playing)
            {
                RespawnActors();
            }
        }

        public override INavMap CreateNavMap()
        {
            return new NavGraph(GreyboxLayout.Nodes, GreyboxLayout.Links);
        }

        public Line FindLine(CombatActor actor)
        {
            foreach (Line line in lines)
            {
                if (line.Actor == actor)
                {
                    return line;
                }
            }

            return null;
        }

        private void PrepareRound()
        {
            bool newMatch = state.Round == 1;
            if (newMatch)
            {
                feed.Clear();
            }

            int[] used = new int[2];
            foreach (Line line in lines)
            {
                if (newMatch)
                {
                    line.Eliminations = line.Defeats = 0;
                }

                line.RespawnLeft = 0f;
                Spawn(line.Actor, used[line.Actor.Team]++);
            }

            SetFrozen(true);
        }

        private void RespawnActors()
        {
            for (int i = 0; i < lines.Count; i++)
            {
                Line line = lines[i];
                if (line.Actor.Alive)
                {
                    continue;
                }

                line.RespawnLeft -= CombatActor.TickTime;
                if (line.RespawnLeft <= 0f)
                {
                    Spawn(line.Actor, SafestSpawn(line.Actor.Team));
                    line.Actor.Frozen = false;
                }
            }
        }

        private static void Spawn(CombatActor actor, int index)
        {
            Vector3[] spawns = GreyboxLayout.TeamSpawns(actor.Team);
            actor.Spawn(spawns[index % spawns.Length], actor.Team == 0 ? 0f : 180f);
        }

        /// <summary>The team spawn point whose nearest opponent is the farthest away.</summary>
        private int SafestSpawn(int team)
        {
            Vector3[] spawns = GreyboxLayout.TeamSpawns(team);
            int best = 0;
            float bestDistance = -1f;

            for (int i = 0; i < spawns.Length; i++)
            {
                float nearest = float.MaxValue;
                foreach (Line line in lines)
                {
                    if (line.Actor.Alive && line.Actor.Team != team)
                    {
                        nearest = Mathf.Min(nearest, (line.Actor.Motor.Position - spawns[i]).magnitude);
                    }
                }

                if (nearest > bestDistance)
                {
                    bestDistance = nearest;
                    best = i;
                }
            }

            return best;
        }

        private void SetFrozen(bool frozen)
        {
            foreach (Line line in lines)
            {
                line.Actor.Frozen = frozen;
            }
        }

        private void OnEliminated(CombatActor victim, DamageInfo info)
        {
            Line victimLine = FindLine(victim);
            victimLine.Defeats++;
            victimLine.RespawnLeft = Config.Settings.RespawnDelay;

            // A fall has no attacker: it gives no point.
            string text = NameOf(victim) + " est tombé";
            int team = victim.Team;
            if (info.Attacker != null)
            {
                FindLine(info.Attacker).Eliminations++;
                MatchRules.AddElimination(ref state, info.Attacker.Team);
                text = NameOf(info.Attacker) + (info.Critical ? "  >> tête >>  " : "  >>  ") + NameOf(victim);
                team = info.Attacker.Team;
            }

            if (feed.Count == FeedSize)
            {
                feed.RemoveAt(0);
            }

            feed.Add(new FeedLine { Text = text, Time = Time.time, Team = team });
        }

        /// <summary>Bots are always labelled as such.</summary>
        public static string NameOf(CombatActor actor)
        {
            return actor.IsBot ? actor.DisplayName + " [BOT]" : actor.DisplayName;
        }
    }
}
