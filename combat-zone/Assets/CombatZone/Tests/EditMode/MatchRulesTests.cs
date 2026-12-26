using NUnit.Framework;

namespace CombatZone.Tests
{
    public class MatchRulesTests
    {
        private readonly MatchSettings settings = new MatchSettings();

        private MatchEvent RunUntilEvent(ref MatchState s)
        {
            for (int i = 0; i < 100000; i++)
            {
                MatchEvent e = MatchRules.Step(ref s, settings, 1f / 60f);
                if (e != MatchEvent.None)
                {
                    return e;
                }
            }

            return MatchEvent.None;
        }

        private void PlayRound(ref MatchState s, int a, int b)
        {
            Assert.AreEqual(MatchEvent.RoundStarted, RunUntilEvent(ref s));
            for (int i = 0; i < a; i++) { MatchRules.AddElimination(ref s, 0); }
            for (int i = 0; i < b; i++) { MatchRules.AddElimination(ref s, 1); }
        }

        [Test]
        public void TwoRoundsWinTheMatchThenItRestarts()
        {
            MatchState s = MatchState.Create(settings);
            PlayRound(ref s, 15, 3);
            Assert.AreEqual(MatchEvent.RoundEnded, RunUntilEvent(ref s));
            Assert.AreEqual(0, s.Winner);
            Assert.AreEqual(MatchEvent.RoundPreparing, RunUntilEvent(ref s));
            Assert.AreEqual(0, s.ScoreA);
            PlayRound(ref s, 15, 14);
            Assert.AreEqual(MatchEvent.MatchEnded, RunUntilEvent(ref s));
            Assert.AreEqual(2, s.RoundsA);
            Assert.AreEqual(MatchEvent.RoundPreparing, RunUntilEvent(ref s));
            Assert.AreEqual(1, s.Round);
            Assert.AreEqual(0, s.RoundsA);
        }

        [Test]
        public void TimeOutGivesTheRoundToTheLeader()
        {
            MatchState s = MatchState.Create(settings);
            PlayRound(ref s, 2, 5);
            RunUntilEvent(ref s);
            Assert.AreEqual(1, s.Winner);
            Assert.AreEqual(1, s.RoundsB);
        }

        [Test]
        public void EndlessDrawsStillEndTheMatch()
        {
            MatchState s = MatchState.Create(settings);
            for (int round = 1; round <= settings.MaxRounds; round++)
            {
                PlayRound(ref s, 4, 4);
                MatchEvent expected = round < settings.MaxRounds ? MatchEvent.RoundEnded : MatchEvent.MatchEnded;
                Assert.AreEqual(expected, RunUntilEvent(ref s));
                if (round < settings.MaxRounds) { RunUntilEvent(ref s); }
            }

            Assert.AreEqual(MatchState.Draw, s.Winner);
        }

        [Test]
        public void NoPointOutsideTheRound()
        {
            MatchState s = MatchState.Create(settings);
            MatchRules.AddElimination(ref s, 0);
            Assert.AreEqual(0, s.ScoreA);
        }
    }
}
