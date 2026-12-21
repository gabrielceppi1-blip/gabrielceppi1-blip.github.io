using System;

namespace CombatZone
{
    public enum MatchPhase
    {
        Countdown,
        Playing,
        RoundEnd,
        MatchEnd
    }

    public enum MatchEvent
    {
        None,
        RoundPreparing,
        RoundStarted,
        RoundEnded,
        MatchEnded
    }

    [Serializable]
    public class MatchSettings
    {
        public float CountdownTime = 3f;
        public float RoundTime = 180f;
        public int ScoreToWin = 15;
        public int RoundsToWin = 2;
        public int MaxRounds = 5;
        public float RoundEndTime = 5f;
        public float MatchEndTime = 10f;
        public float RespawnDelay = 3f;
    }

    public struct MatchState
    {
        public const int Draw = -1;

        public MatchPhase Phase;
        public float TimeLeft;
        public int Round;
        public int ScoreA;
        public int ScoreB;
        public int RoundsA;
        public int RoundsB;
        // Winner of the last round, then of the match: 0, 1 or Draw.
        public int Winner;

        public static MatchState Create(MatchSettings settings)
        {
            return new MatchState
            {
                Phase = MatchPhase.Countdown,
                TimeLeft = settings.CountdownTime,
                Round = 1,
                Winner = Draw
            };
        }
    }

    /// <summary>Score and rounds, without any scene access. The server will run this in step 4.</summary>
    public static class MatchRules
    {
        public static void AddElimination(ref MatchState s, int team)
        {
            if (s.Phase != MatchPhase.Playing)
            {
                return;
            }

            if (team == 0)
            {
                s.ScoreA++;
            }
            else
            {
                s.ScoreB++;
            }
        }

        public static MatchEvent Step(ref MatchState s, MatchSettings settings, float dt)
        {
            s.TimeLeft -= dt;

            switch (s.Phase)
            {
                case MatchPhase.Countdown:
                    if (s.TimeLeft > 0f)
                    {
                        return MatchEvent.None;
                    }

                    s.Phase = MatchPhase.Playing;
                    s.TimeLeft = settings.RoundTime;
                    return MatchEvent.RoundStarted;

                case MatchPhase.Playing:
                    bool scoreReached = s.ScoreA >= settings.ScoreToWin || s.ScoreB >= settings.ScoreToWin;
                    return s.TimeLeft > 0f && !scoreReached ? MatchEvent.None : EndRound(ref s, settings);

                case MatchPhase.RoundEnd:
                    if (s.TimeLeft > 0f)
                    {
                        return MatchEvent.None;
                    }

                    s.Round++;
                    s.ScoreA = s.ScoreB = 0;
                    s.Phase = MatchPhase.Countdown;
                    s.TimeLeft = settings.CountdownTime;
                    return MatchEvent.RoundPreparing;

                default:
                    if (s.TimeLeft > 0f)
                    {
                        return MatchEvent.None;
                    }

                    s = MatchState.Create(settings);
                    return MatchEvent.RoundPreparing;
            }
        }

        private static MatchEvent EndRound(ref MatchState s, MatchSettings settings)
        {
            s.Winner = Leader(s.ScoreA, s.ScoreB);
            if (s.Winner == 0)
            {
                s.RoundsA++;
            }
            else if (s.Winner == 1)
            {
                s.RoundsB++;
            }

            // A drawn round counts for nobody, so a round limit keeps the match finite.
            bool over = s.RoundsA >= settings.RoundsToWin || s.RoundsB >= settings.RoundsToWin || s.Round >= settings.MaxRounds;
            if (!over)
            {
                s.Phase = MatchPhase.RoundEnd;
                s.TimeLeft = settings.RoundEndTime;
                return MatchEvent.RoundEnded;
            }

            s.Winner = Leader(s.RoundsA, s.RoundsB);
            s.Phase = MatchPhase.MatchEnd;
            s.TimeLeft = settings.MatchEndTime;
            return MatchEvent.MatchEnded;
        }

        private static int Leader(int a, int b)
        {
            return a == b ? MatchState.Draw : a > b ? 0 : 1;
        }
    }
}
