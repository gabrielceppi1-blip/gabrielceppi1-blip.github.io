using System;
using System.Collections.Generic;
using System.Runtime.InteropServices.JavaScript;
using System.Text;
using UnityEngine;

namespace CombatZone.Essai
{
    public class Fighter
    {
        public string Name;
        public int Team;
        public BoxWorld World;
        public BotBrain Brain;
        public MotorState Motor;
        public MotorState Before;
        public WeaponState Weapon;
        public WeaponStats Stats;
        public float Yaw;
        public float Pitch;
        public float Health = 100f;
        public float Armor;
        public float SinceDamage;
        public float RespawnLeft;
        public bool Alive;
        public Fighter Target;
        public PlayerButtons Buttons;

        public Vector3 Eye
        {
            get { return Motor.Position + Vector3.up * Motor.EyeHeight; }
        }

        public Vector3 Chest
        {
            get { return Motor.Position + Vector3.up * (Motor.Height * 0.65f); }
        }
    }

    /// <summary>
    /// The trial version: the rules, bots, movement and weapon of the Unity project, without
    /// Unity. It replaces the directors and the physics, and sends numbers to the display.
    /// </summary>
    public class Game
    {
        private const float Dt = 1f / 60f;
        private const int Match = 0;
        private const float MaxPitch = 85f;
        private static readonly string[] Names = { "Toi", "Dune", "Silex", "Mistral", "Ocre", "Cobalt", "Vertige", "Ferraille", "Quartz", "Zénith", "Braisier" };

        private readonly int mode;
        private readonly MovementSettings movement = new MovementSettings();
        private readonly WeaponStats[] tiers;
        private readonly List<Fighter> all = new List<Fighter>();
        private readonly MatchSettings matchSettings = new MatchSettings();
        private readonly List<double> tracers = new List<double>();
        private readonly List<double> output = new List<double>();
        private readonly List<string> news = new List<string>();
        private readonly TouchControls touch = new TouchControls(TouchLayout.Default());
        private readonly TouchPoint[] points = new TouchPoint[10];
        private readonly SignalMap map;
        private readonly SignalMatch signal;
        private readonly Vector3[] drops;
        private MatchState match;
        private bool frozen;
        private float dropLeft = 20f;
        private int tick;
        private float late;
        private float yaw;
        private float pitch;
        private Vector2 move;
        private PlayerButtons held;
        private PlayerButtons tapped;
        private int hitMark;
        private int shots;
        private float hurt;

        public Game(int mode, int seed)
        {
            this.mode = mode;
            WeaponStats basic = new WeaponStats();
            tiers = new[] { basic, basic.ForRarity(1), basic.ForRarity(2) };
            BoxWorld world = new BoxWorld();
            List<GreyboxBox> boxes = new List<GreyboxBox>();
            INavMap nav;
            int count;
            if (mode == Match)
            {
                foreach (GreyboxBox box in GreyboxLayout.Boxes)
                {
                    // The simplified collisions of this version have no slopes.
                    if (box.SlopeX == 0f)
                    {
                        boxes.Add(box);
                    }
                }

                boxes.AddRange(GreyboxLayout.MatchBoxes);
                world.HasZipline = true;
                world.ZipStart = GreyboxLayout.ZiplineStart;
                world.ZipEnd = GreyboxLayout.ZiplineEnd;
                Vector3[] nodes = GreyboxLayout.Nodes.AsSpan(0, 31).ToArray();
                nav = new NavGraph(nodes, Array.FindAll(GreyboxLayout.Links, l => l.From < 31 && l.To < 31));
                count = 6;
            }
            else
            {
                map = new SignalMap(1);
                boxes.AddRange(map.Boxes);
                nav = map;
                count = 11;
            }

            foreach (GreyboxBox box in boxes)
            {
                world.Add(box.Center, box.Size);
            }

            Boxes = boxes;
            int[] teams = new int[count];
            for (int i = 0; i < count; i++)
            {
                teams[i] = mode == Match ? i / 3 : i / 4;
                all.Add(new Fighter
                {
                    Name = i == 0 ? Names[0] : Names[i] + " [BOT]",
                    Team = teams[i],
                    World = world.Share(),
                    Stats = basic,
                    // Aiming with a thumb is hard: the rivals are the easy ones here.
                    Brain = i == 0 ? null : new BotBrain(teams[i] == 0 ? new BotSettings() : BotSettings.Easy(), nav, seed + i)
                });
            }

            if (mode == Match)
            {
                match = MatchState.Create(matchSettings);
                PrepareRound();
                return;
            }

            signal = new SignalMatch(new SignalSettings(), map, teams, seed);
            System.Random random = new System.Random(seed);
            drops = new Vector3[3];
            for (int i = 0; i < drops.Length; i++)
            {
                drops[i] = map.Node(map.Nearest(SignalMap.Districts[random.Next(SignalMap.Districts.Length)].Center));
            }
        }

        public List<GreyboxBox> Boxes { get; }

        private Fighter Me
        {
            get { return all[0]; }
        }

        private bool Choosing
        {
            get { return mode != Match && dropLeft > 0f; }
        }

        public void Drop(float x, float z)
        {
            drops[0] = map.Node(map.Nearest(new Vector3(x, 0f, z)));
        }

        public void Launch()
        {
            dropLeft = Mathf.Min(dropLeft, 0.01f);
        }

        public string News()
        {
            string text = string.Join("\n", news);
            news.Clear();
            return text;
        }

        /// <param name="input">time, buttons, move x/y, view x/y in degrees, aspect, then id/x/y per finger.</param>
        public double[] Frame(double[] input)
        {
            tracers.Clear();
            hitMark = shots = 0;
            hurt = 0f;
            ReadInput(input);

            // After a long pause the game does not try to catch up.
            late = Mathf.Min(late + (float)input[0], Dt * 5f);
            while (late >= Dt)
            {
                late -= Dt;
                tick++;
                if (mode == Match)
                {
                    TickMatch();
                }
                else
                {
                    TickSignal();
                }

                tapped = PlayerButtons.None;
            }

            return Write(late / Dt);
        }

        private void ReadInput(double[] input)
        {
            int fingers = Math.Min(points.Length, (input.Length - 7) / 3);
            for (int i = 0; i < fingers; i++)
            {
                points[i] = new TouchPoint { Id = (int)input[7 + i * 3], Position = new Vector2((float)input[8 + i * 3], (float)input[9 + i * 3]) };
            }

            touch.Step(points, fingers, (float)input[6]);
            PlayerButtons now = (PlayerButtons)(int)input[1] | touch.Held;
            tapped |= now;
            held = now;
            move = Vector2.ClampMagnitude(new Vector2((float)input[2], (float)input[3]) + touch.Move, 1f);

            Vector2 look = new Vector2((float)input[4], (float)input[5]) + touch.LookDelta * 150f;
            look *= Mathf.Lerp(1f, 0.7f, Me.Weapon.AimBlend);
            if (Me.Alive)
            {
                Vector2 recoil = Me.Weapon.Recoil;
                look.x = Absorb(ref recoil.x, look.x);
                look.y = Absorb(ref recoil.y, look.y);
                Me.Weapon.Recoil = recoil;
                yaw = (yaw + look.x) % 360f;
                pitch = Mathf.Clamp(pitch - look.y, -MaxPitch, MaxPitch);
            }
        }

        private static float Absorb(ref float recoil, float look)
        {
            if (recoil * look >= 0f)
            {
                return look;
            }

            float used = Mathf.Min(Mathf.Abs(recoil), Mathf.Abs(look)) * (look > 0f ? 1f : -1f);
            recoil += used;
            return look - used;
        }

        // ---------- Match ----------

        private void TickMatch()
        {
            switch (MatchRules.Step(ref match, matchSettings, Dt))
            {
                case MatchEvent.RoundPreparing:
                    PrepareRound();
                    break;
                case MatchEvent.RoundStarted:
                    frozen = false;
                    break;
                case MatchEvent.RoundEnded:
                case MatchEvent.MatchEnded:
                    frozen = true;
                    break;
            }

            StepFighters();
            foreach (Fighter f in all)
            {
                f.SinceDamage += Dt;
                if (f.Alive && f.SinceDamage > 5f)
                {
                    f.Health = Mathf.Min(100f, f.Health + 25f * Dt);
                }

                if (!f.Alive && !frozen && (f.RespawnLeft -= Dt) <= 0f)
                {
                    Place(f, SafestSpawn(f.Team), f.Team == 0 ? 0f : 180f);
                }
            }
        }

        private void PrepareRound()
        {
            for (int i = 0; i < all.Count; i++)
            {
                Place(all[i], GreyboxLayout.TeamSpawns(all[i].Team)[i % 3], all[i].Team == 0 ? 0f : 180f);
            }

            frozen = true;
        }

        private Vector3 SafestSpawn(int team)
        {
            Vector3 best = Vector3.zero;
            float bestDistance = -1f;
            foreach (Vector3 spawn in GreyboxLayout.TeamSpawns(team))
            {
                float nearest = float.MaxValue;
                foreach (Fighter f in all)
                {
                    if (f.Alive && f.Team != team)
                    {
                        nearest = Mathf.Min(nearest, (f.Motor.Position - spawn).magnitude);
                    }
                }

                if (nearest > bestDistance)
                {
                    bestDistance = nearest;
                    best = spawn;
                }
            }

            return best;
        }

        // ---------- Battle royale ----------

        private void TickSignal()
        {
            if (Choosing)
            {
                dropLeft -= Dt;
                if (!Choosing)
                {
                    SignalMatch.SpreadDrops(drops, map, tick);
                    for (int i = 0; i < all.Count; i++)
                    {
                        int seat = i % 4;
                        Place(all[i], drops[all[i].Team] + new Vector3(seat % 2 * 2f - 1f, 130f, seat / 2 * 2f - 1f), 0f);
                    }
                }

                return;
            }

            if (signal.Over)
            {
                frozen = true;
                return;
            }

            for (int i = 1; i < all.Count; i++)
            {
                if ((tick + i) % 60 == 0 && all[i].Alive)
                {
                    all[i].Brain.SetObjective(signal.ObjectiveFor(i));
                }
            }

            StepFighters();
            for (int i = 0; i < all.Count; i++)
            {
                SignalPlayer p = signal.Players[i];
                p.Position = all[i].Motor.Position;
                p.Health = all[i].Health;
                p.Armor = all[i].Armor;
                p.Buttons = all[i].Buttons;
            }

            signal.Step(Dt);
            for (int i = 0; i < all.Count; i++)
            {
                ApplySignal(all[i], signal.Players[i]);
            }

            signal.TakeNews(news);
        }

        private void ApplySignal(Fighter f, SignalPlayer p)
        {
            if (p.ComesBack)
            {
                Place(f, p.ComeBackPoint, 0f);
            }

            if (!f.Alive)
            {
                return;
            }

            if (f.Stats != tiers[(int)p.Weapon])
            {
                f.Stats = tiers[(int)p.Weapon];
                f.Weapon = WeaponState.Create(f.Stats);
            }

            f.Armor += p.GainedArmor;
            f.Health = Mathf.Min(100f, f.Health + p.GainedHealth) - p.StormDamage;
            if (p.GadgetFired)
            {
                f.Motor.Velocity += PlayerMotor.Forward(f.Yaw) * 9f;
                f.Motor.Velocity.y = 9f;
                f.Motor.Mode = MotorMode.Air;
            }

            if (f.Health <= 0f)
            {
                Eliminate(f, f.Name + " est perdu dans la tempête");
            }
        }

        // ---------- Fighters ----------

        private void Place(Fighter f, Vector3 position, float facing)
        {
            f.World.Teleport(position);
            f.Motor = f.Before = MotorState.Create(position, movement);
            f.Weapon = WeaponState.Create(f.Stats);
            f.Yaw = facing;
            f.Pitch = 0f;
            f.Health = 100f;
            f.Armor = 0f;
            f.SinceDamage = 0f;
            f.Target = null;
            f.Alive = true;
            f.Brain?.Reset(facing);
            if (f == Me)
            {
                yaw = facing;
                pitch = 0f;
                touch.Reset();
            }
        }

        private void StepFighters()
        {
            for (int i = 0; i < all.Count; i++)
            {
                Fighter f = all[i];
                f.Before = f.Motor;
                f.Buttons = PlayerButtons.None;
                if (!f.Alive)
                {
                    continue;
                }

                PlayerCommand cmd = f.Brain == null ? MyCommand() : BotCommand(f, i);
                if (frozen)
                {
                    cmd.Move = Vector2.zero;
                    cmd.Buttons = PlayerButtons.None;
                }

                f.Buttons = cmd.Buttons;
                f.Yaw = cmd.Yaw;
                f.Pitch = cmd.Pitch;
                PlayerMotor.Step(ref f.Motor, cmd, movement, f.World, Dt);

                bool grounded = f.Motor.Mode == MotorMode.Ground || f.Motor.Mode == MotorMode.Slide;
                float spread = WeaponLogic.Spread(f.Weapon, f.Stats, f.Motor.HorizontalSpeed, grounded);
                if (WeaponLogic.Step(ref f.Weapon, cmd, f.Stats, Dt))
                {
                    Fire(f, cmd, spread);
                    WeaponLogic.AddRecoil(ref f.Weapon, f.Stats);
                }
            }
        }

        private PlayerCommand MyCommand()
        {
            Vector2 recoil = Me.Weapon.Recoil;
            return new PlayerCommand
            {
                Tick = tick,
                Move = move,
                Yaw = yaw + recoil.x,
                Pitch = Mathf.Clamp(pitch - recoil.y, -MaxPitch, MaxPitch),
                Buttons = held | tapped
            };
        }

        private PlayerCommand BotCommand(Fighter f, int index)
        {
            if ((tick + index) % 6 == 0 || (f.Target != null && !f.Target.Alive))
            {
                f.Target = FindTarget(f);
            }

            BotSenses senses = new BotSenses { Motor = f.Motor, Weapon = f.Weapon, TargetVisible = f.Target != null };
            if (f.Target != null)
            {
                senses.TargetPoint = f.Target.Chest;
            }

            PlayerCommand cmd = f.Brain.Think(senses, tick + index * 7, Dt);
            if (signal != null)
            {
                cmd.Buttons |= signal.ButtonsFor(index, f.Brain.InFight);
            }

            return cmd;
        }

        private Fighter FindTarget(Fighter f)
        {
            Fighter best = null;
            float bestDistance = float.MaxValue;
            foreach (Fighter other in all)
            {
                float distance = (other.Chest - f.Eye).magnitude;
                if (other.Team != f.Team && other.Alive && distance < bestDistance
                    && f.Brain.CanSee(f.Eye, other.Chest) && !f.World.Blocked(f.Eye, other.Chest))
                {
                    best = other;
                    bestDistance = distance;
                }
            }

            return best;
        }

        private void Fire(Fighter f, in PlayerCommand cmd, float spread)
        {
            Vector2 offset = WeaponLogic.SpreadOffset(cmd.Tick, spread);
            Vector3 direction = PlayerMotor.Direction(cmd.Yaw + offset.x, cmd.Pitch + offset.y);
            Vector3 eye = f.Eye;
            float distance = f.World.Cast(eye, eye + direction * f.Stats.MaxRange) * f.Stats.MaxRange;
            Fighter victim = null;
            bool head = false;

            foreach (Fighter other in all)
            {
                if (other == f || !other.Alive)
                {
                    continue;
                }

                float d = HitAt(other, eye, direction, out bool critical);
                if (d < distance)
                {
                    distance = d;
                    victim = other;
                    head = critical;
                }
            }

            Vector3 end = eye + direction * distance;
            tracers.Add(all.IndexOf(f));
            tracers.Add(end.x);
            tracers.Add(end.y);
            tracers.Add(end.z);
            tracers.Add(victim != null ? 1 : 0);
            shots += f == Me ? 1 : 0;

            // Bullets stop on team-mates but do not hurt them.
            if (victim != null && victim.Team != f.Team && !frozen)
            {
                Hurt(f, victim, f.Stats.DamageAt(distance) * (head ? 1.6f : 1f), head);
            }
        }

        /// <summary>Distance to the body, seen as a vertical cylinder with the head on top.</summary>
        private static float HitAt(Fighter target, Vector3 eye, Vector3 direction, out bool head)
        {
            const float Radius = 0.3f;
            head = false;
            Vector3 to = target.Motor.Position - eye;
            float flat = direction.x * direction.x + direction.z * direction.z;
            if (flat < 1e-6f)
            {
                return float.MaxValue;
            }

            float along = (to.x * direction.x + to.z * direction.z) / flat;
            float x = direction.x * along - to.x;
            float z = direction.z * along - to.z;
            float room = Radius * Radius - x * x - z * z;
            if (along <= 0f || room < 0f)
            {
                return float.MaxValue;
            }

            float distance = Mathf.Max(0f, along - Mathf.Sqrt(room / flat));
            float y = direction.y * distance - to.y;
            float top = target.Motor.Height;
            head = y > top - 0.35f;
            return y < 0f || y > top || (head && x * x + z * z > 0.04f) ? float.MaxValue : distance;
        }

        private void Hurt(Fighter from, Fighter victim, float damage, bool head)
        {
            float absorbed = Mathf.Min(victim.Armor, damage);
            victim.Armor -= absorbed;
            victim.Health -= damage - absorbed;
            victim.SinceDamage = 0f;
            victim.Brain?.OnDamaged(from.Motor.Position);
            hurt += victim == Me ? damage : 0f;
            if (from == Me)
            {
                hitMark = Math.Max(hitMark, victim.Health <= 0f ? 3 : head ? 2 : 1);
            }

            if (victim.Health <= 0f)
            {
                MatchRules.AddElimination(ref match, from.Team);
                Eliminate(victim, from.Name + (head ? "  >> tête >>  " : "  >>  ") + victim.Name);
            }
        }

        private void Eliminate(Fighter f, string text)
        {
            f.Alive = false;
            f.Health = 0f;
            f.RespawnLeft = matchSettings.RespawnDelay;
            news.Add(text);
            signal?.Eliminate(signal.Players[all.IndexOf(f)]);
        }

        // ---------- Display ----------

        private double[] Write(float blend)
        {
            Vector2 recoil = Me.Weapon.Recoil;
            Vector3 eye = Vector3.Lerp(Me.Before.Position, Me.Motor.Position, blend)
                + Vector3.up * Mathf.Lerp(Me.Before.EyeHeight, Me.Motor.EyeHeight, blend);
            output.Clear();
            Add(eye);
            Add(yaw + recoil.x, Mathf.Clamp(pitch - recoil.y, -MaxPitch, MaxPitch), Me.Weapon.AimBlend); // 3-5
            Add(Me.Health, Me.Armor, Me.Weapon.Ammo, Me.Stats.MagazineSize, Me.Weapon.ReloadLeft); // 6-10
            Add(hitMark, shots, hurt, Me.Alive ? 1 : 0, Me.Motor.HorizontalSpeed); // 11-15
            Add(touch.StickActive ? 1 : 0, touch.StickOrigin.x, touch.StickOrigin.y, (int)(held | touch.Held), (int)Me.Motor.Mode); // 16-20
            if (mode == Match)
            {
                Add(match.ScoreA, match.ScoreB, match.TimeLeft, match.RoundsA, match.RoundsB, (int)match.Phase, match.Winner, match.Round, Me.RespawnLeft); // 21-29
            }
            else
            {
                WriteSignal();
            }

            while (output.Count < 50)
            {
                output.Add(0);
            }

            Add(all.Count); // 50
            foreach (Fighter f in all)
            {
                Add(Vector3.Lerp(f.Before.Position, f.Motor.Position, blend));
                Add(f.Yaw, f.Pitch, f.Alive ? 1 : 0, f.Team, f.Motor.Height, f.Health);
            }

            Add(tracers.Count / 5);
            output.AddRange(tracers);
            if (signal != null)
            {
                int at = output.Count;
                Add(0);
                foreach (LootItem item in signal.Loot)
                {
                    if (!item.Taken && (item.Position - eye).sqrMagnitude < 19600f)
                    {
                        Add(item.Position);
                        Add((int)item.Kind, (int)item.Rarity);
                        output[at]++;
                    }
                }
            }

            return output.ToArray();
        }

        private void WriteSignal()
        {
            StormCircle now = signal.Storm.At(signal.Time, out StormCircle next, out float wait, out _);
            SignalPlayer p = signal.Players[0];
            int alive = 0;
            foreach (Fighter f in all)
            {
                alive += f.Alive ? 1 : 0;
            }

            float antenna = -1f;
            foreach (Antenna a in signal.Antennas)
            {
                if (Me.Alive && signal.HasReturnable(0) && (a.Position - Me.Motor.Position).magnitude < 3f)
                {
                    antenna = a.Progress;
                }
            }

            Add(now.Center.x, now.Center.z, now.Radius, next.Center.x, next.Center.z, next.Radius, wait); // 21-27
            Add(Choosing ? dropLeft : 0f, drops[0].x, drops[0].z, alive, p.Heals, p.Gadgets, (int)p.Weapon, p.HealProgress); // 28-35
            Add(antenna, signal.FinalLit ? 1 : 0, signal.FinalTeam, signal.FinalProgress, signal.Over ? 1 : 0, signal.Winner); // 36-41
            Add(signal.CanReturn(p) ? 1 : 0, signal.Storm.FinalPoint.x, signal.Storm.FinalPoint.z); // 42-44
        }

        private void Add(Vector3 v)
        {
            Add(v.x, v.y, v.z);
        }

        private void Add(params double[] values)
        {
            output.AddRange(values);
        }
    }

    public static partial class App
    {
        private static Game game;

        public static void Main()
        {
        }

        [JSExport]
        internal static double[] Start(int mode, int seed)
        {
            game = new Game(mode, seed);
            List<double> list = new List<double>();
            foreach (GreyboxBox b in game.Boxes)
            {
                list.AddRange(new double[] { b.Center.x, b.Center.y, b.Center.z, b.Size.x, b.Size.y, b.Size.z, (int)b.Color });
            }

            return list.ToArray();
        }

        [JSExport]
        internal static double[] Frame(double[] input)
        {
            return game.Frame(input);
        }

        [JSExport]
        internal static string News()
        {
            return game.News();
        }

        [JSExport]
        internal static void Drop(double x, double z)
        {
            game.Drop((float)x, (float)z);
        }

        [JSExport]
        internal static void Launch()
        {
            game.Launch();
        }

        /// <summary>Buttons as label|action|right|top|radius lines, and districts as name|x|z|radius.</summary>
        [JSExport]
        internal static string Layout()
        {
            StringBuilder text = new StringBuilder();
            foreach (TouchButton b in TouchLayout.Default().Buttons)
            {
                text.Append(FormattableString.Invariant($"{b.Label}|{(int)b.Action}|{b.FromRight}|{b.FromTop}|{b.Radius}\n"));
            }

            text.Append('#');
            foreach (District d in SignalMap.Districts)
            {
                text.Append(FormattableString.Invariant($"{d.Name}|{d.Center.x}|{d.Center.z}|{d.Radius}\n"));
            }

            return text.ToString();
        }
    }
}
