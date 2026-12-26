using System;
using System.Collections.Generic;
using System.Runtime.InteropServices.JavaScript;
using System.Text;
using UnityEngine;

namespace CombatZone.Essai
{
    /// <summary>Runs the battle royale, reads the player's hands and sends numbers to the display.</summary>
    public class Royale
    {
        private const float MaxPitch = 85f;
        private readonly TouchControls touch = new TouchControls(Layout());
        private readonly TouchPoint[] points = new TouchPoint[10];
        private readonly List<double> output = new List<double>(4096);
        private readonly StringBuilder news = new StringBuilder();
        private float late;
        private float yaw;
        private float pitch;
        private Vector2 move;
        private PlayerButtons held;
        private PlayerButtons tapped;
        private FighterStage lastStage;
        private int watched;

        public Royale(int teamSize, int seed)
        {
            Sim = new RoyaleSim(teamSize, seed, 60, map ??= new CityMap(1));
            yaw = Mathf.Atan2(Sim.PlaneDirection.x, Sim.PlaneDirection.z) * Mathf.Rad2Deg;
            pitch = 25f;
        }

        // The city is always the same: built once.
        private static CityMap map;

        public RoyaleSim Sim { get; }

        public static CityMap Map
        {
            get { return map; }
        }

        public static TouchLayout Layout()
        {
            return new TouchLayout
            {
                Buttons = new[]
                {
                    new TouchButton("fire", PlayerButtons.Fire, 0.33f, 0.66f, 0.1f),
                    new TouchButton("aim", PlayerButtons.Aim, 0.13f, 0.5f, 0.07f, true),
                    new TouchButton("jump", PlayerButtons.Jump, 0.12f, 0.71f, 0.075f),
                    new TouchButton("crouch", PlayerButtons.Slide, 0.23f, 0.89f, 0.065f),
                    new TouchButton("reload", PlayerButtons.Reload, 0.47f, 0.88f, 0.055f),
                    new TouchButton("use", PlayerButtons.Use, 0.36f, 0.42f, 0.06f),
                    new TouchButton("plate", PlayerButtons.Heal, 0.62f, 0.89f, 0.055f),
                    new TouchButton("swap", PlayerButtons.Swap, 0.52f, 0.72f, 0.05f)
                }
            };
        }

        public string News()
        {
            string text = news.ToString();
            news.Clear();
            return text;
        }

        private RoyaleFighter Me
        {
            get { return Sim.Me; }
        }

        /// <param name="input">time, buttons, move x/y, view x/y in degrees, aspect, then id/x/y per finger.</param>
        public double[] Frame(double[] input)
        {
            Sim.Shots.Clear();
            Sim.LocalHit = 0;
            Sim.LocalHurt = 0f;
            ReadInput(input);

            // After a long pause the game does not try to catch up.
            late = Mathf.Min(late + (float)input[0], RoyaleSim.Dt * 5f);
            while (late >= RoyaleSim.Dt)
            {
                late -= RoyaleSim.Dt;
                Vector2 recoil = Me.Gun.State.Recoil;
                Sim.Step(new PlayerCommand
                {
                    Tick = Sim.Tick, Move = move, Yaw = yaw + recoil.x,
                    Pitch = Mathf.Clamp(pitch - recoil.y, -MaxPitch, MaxPitch), Buttons = held | tapped
                });
                tapped = PlayerButtons.None;
                if (Me.Stage != lastStage)
                {
                    StageChanged();
                }
            }

            foreach (string line in Sim.News)
            {
                news.Append(line).Append('\n');
            }

            Sim.News.Clear();
            return Write(late / RoyaleSim.Dt);
        }

        private void StageChanged()
        {
            lastStage = Me.Stage;
            touch.Reset();
            if (Me.Stage == FighterStage.Duel)
            {
                yaw = Sim.DuelOf(Me).A == Me ? 90f : 270f;
                pitch = 0f;
            }
            else if (Me.Stage == FighterStage.Ground)
            {
                pitch = 0f;
            }
            else if (Me.Stage == FighterStage.Falling)
            {
                pitch = 40f;
            }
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
            // The more the sight magnifies, the slower the view turns.
            float view = Arsenal.All[Mathf.Max(0, Me.Gun.Kind)].Stats.AimFieldOfView;
            look *= Mathf.Lerp(1f, view / 75f, Me.Gun.State.AimBlend);
            if (fingers > 0 && Me.Fights && AimNearEnemy())
            {
                // Thumbs are not precise: the view slows down on an enemy.
                look *= 0.55f;
            }

            Vector2 recoil = Me.Gun.State.Recoil;
            look.x = Absorb(ref recoil.x, look.x);
            look.y = Absorb(ref recoil.y, look.y);
            Me.Gun.State.Recoil = recoil;
            yaw = (yaw + look.x) % 360f;
            pitch = Mathf.Clamp(pitch - look.y, -MaxPitch, MaxPitch);
        }

        private bool AimNearEnemy()
        {
            Vector3 forward = PlayerMotor.Direction(yaw, pitch);
            foreach (RoyaleFighter f in Sim.All)
            {
                Vector3 d = f.Chest - Me.Eye;
                float distance = d.magnitude;
                if (f.Team != Me.Team && f.Fights && distance < 70f && Vector3.Dot(d, forward) > distance * Mathf.Cos(Mathf.Max(0.035f, 0.6f / distance))
                    && !Me.World.Blocked(Me.Eye, f.Chest))
                {
                    return true;
                }
            }

            return false;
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

        /// <summary>Who the camera follows: me, or someone still playing once I am out.</summary>
        private RoyaleFighter Watched()
        {
            if (Me.Stage != FighterStage.Out && Me.Stage != FighterStage.Waiting)
            {
                return Me;
            }

            RoyaleFighter now = Sim.All[watched];
            if (watched > 0 && (now.Fights || now.InSky))
            {
                return now;
            }

            for (int i = 1; i < Sim.TeamSize; i++)
            {
                if (Sim.All[i].Fights || Sim.All[i].InSky)
                {
                    watched = i;
                    return Sim.All[i];
                }
            }

            if (Me.LastAttacker > 0 && Sim.All[Me.LastAttacker].Fights)
            {
                watched = Me.LastAttacker;
                return Sim.All[watched];
            }

            foreach (RoyaleFighter f in Sim.All)
            {
                if (f.Fights)
                {
                    watched = f.Index;
                    return f;
                }
            }

            return Me;
        }

        // ---------- Display ----------

        private double[] Write(float blend)
        {
            RoyaleFighter w = Watched();
            GunSlot gun = w.Gun;
            Firearm arm = Arsenal.All[Mathf.Max(0, gun.Kind)];
            Vector2 recoil = gun.State.Recoil;
            Vector3 eye = Vector3.Lerp(w.Before.Position, w.Motor.Position, blend)
                + Vector3.up * Mathf.Lerp(w.Before.EyeHeight, w.Motor.EyeHeight, blend);
            output.Clear();
            Add(eye);
            Add(w == Me ? yaw + recoil.x : w.Command.Yaw, w == Me ? Mathf.Clamp(pitch - recoil.y, -MaxPitch, MaxPitch) : w.Command.Pitch); // 3 4
            Add(gun.State.AimBlend, w.Health, w.Armor, gun.State.Ammo, gun.Reserve); // 5-9
            Add(gun.State.ReloadLeft / arm.Stats.ReloadTime, gun.Kind, w.Slots[1 - w.Active].Kind, w.SwapLeft, w.PlateLeft); // 10-14
            Add((int)Me.Stage, w.Index, w.Motor.HorizontalSpeed, (int)w.Motor.Mode, arm.Stats.AimFieldOfView); // 15-19
            Add(Sim.LocalHit, Sim.LocalHurt, Sim.LocalHurtFrom.x, Sim.LocalHurtFrom.z); // 20-23
            Add(touch.StickActive ? 1 : 0, touch.StickOrigin.x, touch.StickOrigin.y, (int)(held | touch.Held)); // 24-27
            Add(Sim.ZoneCenter.x, Sim.ZoneCenter.z, Sim.ZoneRadius, Sim.NextCenter.x, Sim.NextCenter.z, Sim.NextRadius); // 28-33
            Add(Sim.ZoneWait, Sim.Stage, Sim.AliveCount, Sim.AliveTeams(), Me.Kills, Me.Place); // 34-39
            Vector3 plane = Sim.PlaneStart + Sim.PlaneDirection * (Sim.PlaneTravel + blend);
            Add(plane);
            Add(Sim.PlaneDirection.x, Sim.PlaneDirection.z, Sim.PlaneTravel / Sim.PlaneLength); // 40-45
            Add(Me.Cash, Me.Plates, Me.RadarLeft, Sim.AtShop(Me) ? 1 : 0, Sim.LostMate(Me) != null ? 1 : 0, Sim.Over ? 1 : 0, Sim.WinnerTeam); // 46-52
            Duel duel = Sim.DuelOf(Me);
            RoyaleFighter rival = duel == null ? null : duel.A == Me ? duel.B : duel.A;
            Add(duel?.Countdown ?? 0f, duel?.Left ?? 0f, rival?.Health ?? 0f, Sim.Queue.Count, Sim.DuelsOpen ? 1 : 0, Me.DuelUsed ? 1 : 0); // 53-58
            RoyaleLoot reach = Me.Stage == FighterStage.Ground ? Sim.WeaponInReach(Me) : null;
            Add(reach?.Kind ?? -1, Sim.Time, w.Motor.Position.y - w.World.FloorUnder(w.Motor.Position + Vector3.up * 0.1f), w.Motor.Height); // 59-62

            while (output.Count < 64)
            {
                output.Add(0);
            }

            Add(Sim.All.Count); // 64
            foreach (RoyaleFighter f in Sim.All)
            {
                bool shown = f.Fights || f.InSky;
                bool marked = shown && f.Stage != FighterStage.Duel && f.Team != Me.Team && (Me.RadarLeft > 0f || f.SeenLeft > 0f);
                int flags = (f.Gun.State.ReloadLeft > 0f ? 1 : 0) | (f.Gun.State.AimBlend > 0.5f ? 2 : 0) | (marked ? 4 : 0) | (f.PlateLeft > 0f ? 8 : 0);
                Add(Vector3.Lerp(f.Before.Position, f.Motor.Position, blend));
                Add(f.Command.Yaw, f.Command.Pitch, (int)f.Stage, f.Team, f.Motor.Height, f.Gun.Kind, flags, (int)f.Motor.Mode, f.Health);
            }

            Add(Sim.Shots.Count);
            foreach (ShotTrace s in Sim.Shots)
            {
                Add(s.Who, s.Kind);
                Add(s.End);
                Add(s.Flesh ? 1 : 0);
            }

            List<RoyaleLoot> loot = Sim.LootNear(eye, 55f);
            Add(loot.Count);
            foreach (RoyaleLoot item in loot)
            {
                Add(item.Position);
                Add(item.Kind);
            }

            return output.ToArray();
        }

        private void Add(Vector3 v)
        {
            output.Add(v.x);
            output.Add(v.y);
            output.Add(v.z);
        }

        private void Add(params double[] values)
        {
            output.AddRange(values);
        }
    }

    public static partial class App
    {
        private static Royale game;

        public static void Main()
        {
        }

        [JSExport]
        internal static void Start(int teamSize, int seed)
        {
            game = new Royale(teamSize, seed);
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
        internal static bool Buy(int item)
        {
            return game.Sim.Buy(game.Sim.Me, item);
        }

        /// <summary>11 numbers per box: min, max, material, tint, block, indoor, frame.</summary>
        [JSExport]
        internal static double[] Boxes()
        {
            List<double> list = new List<double>();
            foreach (CityBox b in Royale.Map.Boxes)
            {
                // The boxes of the furniture only stop players and bullets.
                if (b.Tint >= 0)
                {
                    list.AddRange(new double[] { b.Min.x, b.Min.y, b.Min.z, b.Max.x, b.Max.y, b.Max.z, (int)b.Material, b.Tint, b.Lot, b.Indoor ? 1 : 0, b.Frame });
                }
            }

            return list.ToArray();
        }

        /// <summary>4 numbers per frame: x, z, cosine, sine.</summary>
        [JSExport]
        internal static double[] Frames()
        {
            List<double> list = new List<double>();
            foreach (CityFrame f in Royale.Map.Frames)
            {
                list.AddRange(new double[] { f.X, f.Z, f.Cos, f.Sin });
            }

            return list.ToArray();
        }

        /// <summary>3 numbers per block: x, reach, z.</summary>
        [JSExport]
        internal static double[] Lots()
        {
            List<double> list = new List<double>();
            foreach (Vector3 lot in Royale.Map.Lots)
            {
                list.AddRange(new double[] { lot.x, lot.y, lot.z });
            }

            return list.ToArray();
        }

        /// <summary>11 numbers per shape: kind, a, b, two sizes, material, tint.</summary>
        [JSExport]
        internal static double[] Shapes()
        {
            List<double> list = new List<double>();
            foreach (CityShape s in Royale.Map.Shapes)
            {
                list.AddRange(new double[] { (int)s.Kind, s.A.x, s.A.y, s.A.z, s.B.x, s.B.y, s.B.z, s.R0, s.R1, (int)s.Material, s.Tint });
            }

            return list.ToArray();
        }

        /// <summary>Heights of the ground, then those of the country around it, every 40 m from -2000 to 2000.</summary>
        [JSExport]
        internal static double[] Land()
        {
            List<double> list = new List<double>();
            foreach (float h in Royale.Map.Land.Heights)
            {
                list.Add(h);
            }

            for (int i = -50; i <= 50; i++)
            {
                for (int j = -50; j <= 50; j++)
                {
                    list.Add(CityLand.Beyond(i * 40f, j * 40f));
                }
            }

            return list.ToArray();
        }

        /// <summary>For each road: width, dirt, number of points, then x and z of the points.</summary>
        [JSExport]
        internal static double[] Roads()
        {
            List<double> list = new List<double>();
            foreach (CityRoad road in Royale.Map.Land.Roads)
            {
                list.AddRange(new double[] { road.Width, road.Dirt ? 1 : 0, road.Points.Count });
                foreach (Vector3 p in road.Points)
                {
                    list.Add(p.x);
                    list.Add(p.z);
                }
            }

            return list.ToArray();
        }

        /// <summary>7 numbers per prop: kind, position, yaw, block, variant.</summary>
        [JSExport]
        internal static double[] Props()
        {
            List<double> list = new List<double>();
            foreach (CityProp p in Royale.Map.Props)
            {
                list.AddRange(new double[] { (int)p.Kind, p.Position.x, p.Position.y, p.Position.z, p.Yaw, p.Lot, p.Variant });
            }

            return list.ToArray();
        }

        /// <summary>6 numbers per detail: kind, position, yaw, tint.</summary>
        [JSExport]
        internal static double[] Details()
        {
            List<double> list = new List<double>();
            foreach (CityDetail d in Royale.Map.Details)
            {
                list.AddRange(new double[] { (int)d.Kind, d.Position.x, d.Position.y, d.Position.z, d.Yaw, d.Tint });
            }

            return list.ToArray();
        }

        /// <summary>11 numbers per building seen from far: min, max, material, tint, block, floors, frame.</summary>
        [JSExport]
        internal static double[] Shells()
        {
            List<double> list = new List<double>();
            foreach (CityShell s in Royale.Map.Shells)
            {
                list.AddRange(new double[] { s.Min.x, s.Min.y, s.Min.z, s.Max.x, s.Max.y, s.Max.z, (int)s.Material, s.Tint, s.Lot, s.Floors, s.Frame });
            }

            return list.ToArray();
        }

        /// <summary>Touch buttons, places, shops and weapon names, one per line.</summary>
        [JSExport]
        internal static string Info()
        {
            StringBuilder text = new StringBuilder();
            foreach (TouchButton b in Royale.Layout().Buttons)
            {
                text.Append(FormattableString.Invariant($"B|{b.Label}|{(int)b.Action}|{b.FromRight}|{b.FromTop}|{b.Radius}\n"));
            }

            foreach (CityPlace p in CityMap.Places)
            {
                text.Append(FormattableString.Invariant($"P|{p.Name}|{p.Center.x}|{p.Center.z}|{Royale.Map.Land.Height(p.Center.x, p.Center.z)}\n"));
            }

            foreach (Vector3 s in Royale.Map.Shops)
            {
                text.Append(FormattableString.Invariant($"S|{s.x}|{s.z}\n"));
            }

            foreach (Firearm a in Arsenal.All)
            {
                text.Append(FormattableString.Invariant($"W|{a.Name}|{a.Stats.MagazineSize}|{a.Stats.Damage * a.Pellets}|{a.Stats.RoundsPerMinute}|{a.Stats.FalloffEnd}|{a.Stats.ReloadTime}|{(a.Stats.Automatic ? 1 : 0)}\n"));
            }

            text.Append(FormattableString.Invariant($"M|{RoyaleSim.MatePrice}|{RoyaleSim.PlatePrice}|{RoyaleSim.AmmoPrice}|{RoyaleSim.RadarPrice}\n"));
            return text.ToString();
        }
    }
}
