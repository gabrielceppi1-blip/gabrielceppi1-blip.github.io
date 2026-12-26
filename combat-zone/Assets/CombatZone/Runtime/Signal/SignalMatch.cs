using System;
using System.Collections.Generic;
using UnityEngine;

namespace CombatZone
{
    public enum LootKind
    {
        Weapon,
        Plate,
        Heal,
        Gadget
    }

    public enum Rarity
    {
        Courant,
        Rare,
        Signal
    }

    public class LootItem
    {
        public LootKind Kind;
        public Rarity Rarity;
        public Vector3 Position;
        public bool Taken;
    }

    public class Antenna
    {
        public string Name;
        public Vector3 Position;
        public float Progress;
        public int Team = -1;
    }

    [Serializable]
    public class SignalSettings
    {
        public StormSettings Storm = new StormSettings();
        public float PickupRadius = 1.8f;
        public float AntennaRadius = 3f;
        public float AntennaTime = 6f;
        public float FinalRadius = 9f;
        public float FinalHoldTime = 45f;
        public float HealTime = 2.5f;
        public float HealAmount = 60f;
        public float MaxArmor = 75f;
        public int MaxHeals = 3;
        public int MaxGadgets = 2;
    }

    /// <summary>One participant. The caller fills the first group before each Step.</summary>
    public class SignalPlayer
    {
        public Vector3 Position;
        public float Health = 100f;
        public float Armor;
        public PlayerButtons Buttons;

        public int Team;
        public bool Alive = true;
        // Everyone can come back once.
        public bool Returned;
        public Rarity Weapon;
        public int Heals;
        public int Gadgets;
        public float HealProgress;

        // Results of the last Step, applied by the caller.
        public float StormDamage;
        public float GainedHealth;
        public float GainedArmor;
        public bool GadgetFired;
        public bool ComesBack;
        public Vector3 ComeBackPoint;

        internal PlayerButtons Before;
    }

    /// <summary>
    /// Battle royale rules: storm, loot, returns, final antenna, victory. No scene access, so
    /// complete matches can be simulated by the tests and later run on the server.
    /// </summary>
    public class SignalMatch
    {
        public const int NoTeam = -1;

        private readonly SignalSettings settings;
        private readonly List<string> news = new List<string>();
        private readonly SignalMap map;
        private readonly System.Random random;

        public SignalMatch(SignalSettings settings, SignalMap map, int[] teams, int seed)
        {
            this.settings = settings;
            this.map = map;
            random = new System.Random(seed);
            Storm = new Storm(settings.Storm, seed);
            foreach (int team in teams)
            {
                Players.Add(new SignalPlayer { Team = team });
            }

            foreach (District district in SignalMap.Districts)
            {
                Antennas.Add(new Antenna { Name = district.Name, Position = map.Node(map.Nearest(district.Center)) });
            }

            PlaceLoot();
        }

        public Storm Storm { get; private set; }
        public List<SignalPlayer> Players { get; } = new List<SignalPlayer>();
        public List<LootItem> Loot { get; } = new List<LootItem>();
        public List<Antenna> Antennas { get; } = new List<Antenna>();
        public float Time { get; private set; }
        public bool Over { get; private set; }
        public int Winner { get; private set; } = NoTeam;
        public int FinalTeam { get; private set; } = NoTeam;
        public float FinalProgress { get; private set; }

        public bool FinalLit
        {
            get { return Time >= Storm.EndTime; }
        }

        /// <summary>Messages since the last call.</summary>
        public bool TakeNews(List<string> into)
        {
            into.AddRange(news);
            bool any = news.Count > 0;
            news.Clear();
            return any;
        }

        public void Step(float dt)
        {
            if (Over)
            {
                return;
            }

            bool wasLit = FinalLit;
            Time += dt;
            if (FinalLit && !wasLit)
            {
                news.Add("LA DERNIÈRE ANTENNE S'ALLUME : tenez-la 45 secondes");
            }

            StormCircle circle = Storm.At(Time, out _, out _, out float damage);
            foreach (SignalPlayer p in Players)
            {
                p.StormDamage = p.GainedHealth = p.GainedArmor = 0f;
                p.GadgetFired = p.ComesBack = false;
                if (p.Alive)
                {
                    p.StormDamage = circle.Contains(p.Position) ? 0f : damage * dt;
                    PickUp(p);
                    UseItems(p, dt);
                }

                p.Before = p.Buttons;
            }

            StepAntennas(dt);
            StepFinal(dt);
            CheckLastTeam();
        }

        public void Eliminate(SignalPlayer p)
        {
            p.Alive = false;
            p.HealProgress = 0f;
        }

        public bool CanReturn(SignalPlayer p)
        {
            return !p.Alive && !p.Returned && !FinalLit;
        }

        /// <summary>Teams of bots land far from each other and from the first team, whose choice is kept.</summary>
        public static void SpreadDrops(Vector3[] drops, SignalMap map, int seed)
        {
            System.Random random = new System.Random(seed);
            for (int team = 1; team < drops.Length; team++)
            {
                int first = random.Next(SignalMap.Districts.Length);
                float best = -1f;
                for (int i = 0; i < SignalMap.Districts.Length && best < 350f; i++)
                {
                    int d = (first + i) % SignalMap.Districts.Length;
                    Vector3 point = map.Node(map.Nearest(SignalMap.Districts[d].Center));
                    float nearest = float.MaxValue;
                    for (int other = 0; other < team; other++)
                    {
                        nearest = Mathf.Min(nearest, (point - drops[other]).magnitude);
                    }

                    if (nearest > best)
                    {
                        best = nearest;
                        drops[team] = point;
                    }
                }
            }
        }

        public int AliveIn(int team)
        {
            int count = 0;
            foreach (SignalPlayer p in Players)
            {
                count += p.Alive && p.Team == team ? 1 : 0;
            }

            return count;
        }

        // ---------- Loot ----------

        private void PlaceLoot()
        {
            for (int i = 0; i < map.Count; i++)
            {
                Vector3 node = map.Node(i);
                bool rich = SignalMap.DistrictAt(node) >= 0;
                if (random.NextDouble() < (rich ? 0.85 : 0.2))
                {
                    double luck = random.NextDouble() + (rich ? 0.08 : 0.0);
                    Loot.Add(new LootItem
                    {
                        Kind = (LootKind)random.Next(4),
                        Rarity = luck > 0.92 ? Rarity.Signal : luck > 0.65 ? Rarity.Rare : Rarity.Courant,
                        Position = node
                    });
                }
            }
        }

        public bool Wants(SignalPlayer p, LootItem item)
        {
            switch (item.Kind)
            {
                case LootKind.Weapon: return item.Rarity > p.Weapon;
                case LootKind.Plate: return p.Armor < settings.MaxArmor;
                case LootKind.Heal: return p.Heals < settings.MaxHeals;
                default: return p.Gadgets < settings.MaxGadgets;
            }
        }

        private void PickUp(SignalPlayer p)
        {
            foreach (LootItem item in Loot)
            {
                if (item.Taken || (item.Position - p.Position).sqrMagnitude > settings.PickupRadius * settings.PickupRadius || !Wants(p, item))
                {
                    continue;
                }

                item.Taken = true;
                int amount = 1 + (int)item.Rarity;
                switch (item.Kind)
                {
                    case LootKind.Weapon:
                        p.Weapon = item.Rarity;
                        break;
                    case LootKind.Plate:
                        p.GainedArmor += Mathf.Min(25f * amount, settings.MaxArmor - p.Armor);
                        break;
                    case LootKind.Heal:
                        p.Heals = Mathf.Min(settings.MaxHeals, p.Heals + amount);
                        break;
                    default:
                        p.Gadgets = Mathf.Min(settings.MaxGadgets, p.Gadgets + amount);
                        break;
                }

                // One item per tick: the armour above is only applied after this Step.
                return;
            }
        }

        private void UseItems(SignalPlayer p, float dt)
        {
            bool healing = (p.Buttons & PlayerButtons.Heal) != 0 && p.Heals > 0 && p.Health < 100f;
            p.HealProgress = healing ? p.HealProgress + dt : 0f;
            if (p.HealProgress >= settings.HealTime)
            {
                p.HealProgress = 0f;
                p.Heals--;
                p.GainedHealth = settings.HealAmount;
            }

            if ((p.Buttons & ~p.Before & PlayerButtons.Gadget) != 0 && p.Gadgets > 0)
            {
                p.Gadgets--;
                p.GadgetFired = true;
            }
        }

        // ---------- Antennas ----------

        private void StepAntennas(float dt)
        {
            foreach (Antenna antenna in Antennas)
            {
                SignalPlayer user = null;
                foreach (SignalPlayer p in Players)
                {
                    bool near = p.Alive && (p.Position - antenna.Position).magnitude < settings.AntennaRadius;
                    if (near && (p.Buttons & PlayerButtons.Use) != 0 && HasReturnable(p.Team) && (user == null || p.Team == antenna.Team))
                    {
                        user = p;
                    }
                }

                if (user == null || (antenna.Team != NoTeam && antenna.Team != user.Team))
                {
                    antenna.Progress = 0f;
                    antenna.Team = NoTeam;
                    continue;
                }

                if (antenna.Team == NoTeam)
                {
                    antenna.Team = user.Team;
                    news.Add("Équipe " + (user.Team + 1) + " active l'antenne : " + antenna.Name);
                }

                antenna.Progress += dt;
                if (antenna.Progress >= settings.AntennaTime)
                {
                    BringBack(user.Team, antenna.Position);
                    antenna.Progress = 0f;
                    antenna.Team = NoTeam;
                }
            }
        }

        public bool HasReturnable(int team)
        {
            foreach (SignalPlayer p in Players)
            {
                if (p.Team == team && CanReturn(p))
                {
                    return true;
                }
            }

            return false;
        }

        private void BringBack(int team, Vector3 point)
        {
            float side = -2f;
            foreach (SignalPlayer p in Players)
            {
                if (p.Team != team || !CanReturn(p))
                {
                    continue;
                }

                p.Alive = p.Returned = p.ComesBack = true;
                p.ComeBackPoint = p.Position = point + new Vector3(side, 0.05f, 2f);
                p.Health = 100f;
                p.Armor = 0f;
                p.Heals = p.Gadgets = 0;
                p.Weapon = Rarity.Courant;
                side += 2f;
            }

            news.Add("Équipe " + (team + 1) + " : retour au combat");
        }

        private void StepFinal(float dt)
        {
            if (!FinalLit)
            {
                return;
            }

            int holder = NoTeam;
            bool contested = false;
            foreach (SignalPlayer p in Players)
            {
                if (p.Alive && (p.Position - Storm.FinalPoint).magnitude < settings.FinalRadius)
                {
                    contested |= holder != NoTeam && holder != p.Team;
                    holder = p.Team;
                }
            }

            if (contested)
            {
                return;
            }

            if (holder != NoTeam && (FinalTeam == holder || FinalProgress <= 0f))
            {
                FinalTeam = holder;
                FinalProgress += dt;
            }
            else
            {
                FinalProgress = Mathf.Max(0f, FinalProgress - dt * 2f);
            }

            if (FinalProgress >= settings.FinalHoldTime)
            {
                Win(FinalTeam);
            }
        }

        private void CheckLastTeam()
        {
            if (Over)
            {
                return;
            }

            int last = NoTeam;
            foreach (SignalPlayer p in Players)
            {
                if (!p.Alive)
                {
                    continue;
                }

                if (last != NoTeam && last != p.Team)
                {
                    return;
                }

                last = p.Team;
            }

            Win(last);
        }

        private void Win(int team)
        {
            Over = true;
            Winner = team;
            news.Add(team == NoTeam ? "Personne n'a survécu" : "L'ÉQUIPE " + (team + 1) + " GAGNE");
        }

        // ---------- Bot decisions ----------

        /// <summary>Where a bot should go now: safety, victory, team-mates, then loot.</summary>
        public Vector3 ObjectiveFor(int index)
        {
            SignalPlayer p = Players[index];
            if (FinalLit)
            {
                return Storm.FinalPoint;
            }

            Storm.At(Time, out StormCircle next, out float wait, out _);
            float distance = SignalMap.Flat(p.Position - next.Center);
            float toSafety = distance - next.Radius * 0.8f;

            // Leave early enough to walk there at jogging speed.
            if (toSafety > 0f && toSafety / 4f > wait - 15f)
            {
                return next.Center + (p.Position - next.Center) * (next.Radius * 0.5f / distance);
            }

            Antenna closest = null;
            if (HasReturnable(p.Team))
            {
                foreach (Antenna antenna in Antennas)
                {
                    float d = (antenna.Position - p.Position).magnitude;
                    if (next.Contains(antenna.Position) && d < 500f && (closest == null || d < (closest.Position - p.Position).magnitude))
                    {
                        closest = antenna;
                    }
                }
            }

            if (closest != null)
            {
                return closest.Position;
            }

            LootItem best = null;
            float bestDistance = 260f;
            foreach (LootItem item in Loot)
            {
                float d = (item.Position - p.Position).magnitude;
                if (!item.Taken && d < bestDistance && Wants(p, item) && next.Contains(item.Position))
                {
                    bestDistance = d;
                    best = item;
                }
            }

            // Nothing left to pick up: move towards the middle, where the others will be.
            return best != null ? best.Position : next.Center;
        }

        /// <summary>Extra buttons a bot presses for the items and antennas.</summary>
        public PlayerButtons ButtonsFor(int index, bool inFight)
        {
            SignalPlayer p = Players[index];
            PlayerButtons buttons = PlayerButtons.None;
            if (!inFight && p.Health < 60f && p.Heals > 0)
            {
                buttons |= PlayerButtons.Heal;
            }

            if (HasReturnable(p.Team))
            {
                foreach (Antenna antenna in Antennas)
                {
                    if ((antenna.Position - p.Position).magnitude < settings.AntennaRadius * 0.8f)
                    {
                        buttons |= PlayerButtons.Use;
                    }
                }
            }

            return buttons;
        }
    }
}
