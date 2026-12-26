using System;
using System.Collections.Generic;
using UnityEngine;

namespace CombatZone
{
    public enum FighterStage
    {
        Plane, Falling, Gliding, Ground, Waiting, Duel, Out
    }

    public class GunSlot
    {
        public int Kind = -1;
        public int Reserve;
        public WeaponState State;

        public void Fill(int kind, int magazines = 2)
        {
            Kind = kind;
            State = WeaponState.Create(Arsenal.All[kind].Stats);
            Reserve = Arsenal.All[kind].Stats.MagazineSize * magazines;
        }
    }

    public class RoyaleFighter
    {
        public int Index;
        public string Name;
        public int Team;
        public CityWorld World;
        public BotBrain Brain;
        public MotorState Motor;
        public MotorState Before;
        public PlayerCommand Command;
        public readonly GunSlot[] Slots = { new GunSlot(), new GunSlot() };
        public int Active;
        public float Health = 100f;
        public float Armor;
        public int Plates;
        public int Cash;
        public float PlateLeft;
        public float SwapLeft;
        public float SinceDamage = 100f;
        public float RadarLeft;
        public float SeenLeft;
        public FighterStage Stage;
        public bool DuelUsed;
        public int Kills;
        public int Place;
        public RoyaleFighter Target;
        public int LastAttacker = -1;

        // Bots only.
        public Vector3 Landing;
        public Vector3 Goal;
        public float GoalLeft;

        public GunSlot Gun
        {
            get { return Slots[Active]; }
        }

        public bool Fights
        {
            get { return Stage == FighterStage.Ground || Stage == FighterStage.Duel; }
        }

        public bool InSky
        {
            get { return Stage == FighterStage.Falling || Stage == FighterStage.Gliding; }
        }

        /// <summary>Still able to win the match.</summary>
        public bool Alive
        {
            get { return Stage != FighterStage.Out && Stage != FighterStage.Waiting; }
        }

        public Vector3 Eye
        {
            get { return Motor.Position + Vector3.up * Motor.EyeHeight; }
        }

        public Vector3 Chest
        {
            get { return Motor.Position + Vector3.up * (Motor.Height * 0.68f); }
        }
    }

    public enum RoyaleLootKind
    {
        // 0 to 5: weapons, in the order of the arsenal.
        Ammo = 6, Plate = 7, Cash = 8
    }

    public class RoyaleLoot
    {
        public int Kind;
        public int Amount;
        public Vector3 Position;
        public bool Taken;
    }

    public class Duel
    {
        public int Arena;
        public RoyaleFighter A;
        public RoyaleFighter B;
        public float Countdown = 3f;
        public float Left = 45f;
    }

    public struct ShotTrace
    {
        public int Who;
        public int Kind;
        public Vector3 End;
        public bool Flesh;
    }

    /// <summary>
    /// A whole battle royale: plane, parachute, loot, money, shrinking zone, duel to come back
    /// (solo) or shop to bring the mate back (duo). No display and no input here: a server can run it.
    /// </summary>
    public class RoyaleSim
    {
        public const float Dt = 1f / 60f;
        public const float PlaneHeight = 230f;
        public const float DuelTime = 45f;
        public const int MatePrice = 3000;
        public const int PlatePrice = 1000;
        public const int AmmoPrice = 600;
        public const int RadarPrice = 2500;
        private const float PlaneSpeed = 62f;
        private const float MaxArmor = 150f;
        private const float PlateTime = 1.3f;

        // Waiting time, shrinking time, radius reached, damage per second.
        private static readonly float[,] Stages =
        {
            { 80f, 60f, 290f, 2f }, { 50f, 50f, 165f, 4f }, { 40f, 40f, 85f, 7f }, { 30f, 30f, 38f, 10f }, { 25f, 25f, 9f, 13f }, { 20f, 25f, 0f, 18f }
        };

        private static readonly string[] Names =
        {
            "Vipère", "Ombre", "Kestrel", "Mistral", "Cobalt", "Faucille", "Ronin", "Silex", "Grizzly", "Nomade", "Vortex", "Tonnerre", "Lynx",
            "Saphir", "Brasier", "Quartz", "Zénith", "Orage", "Falco", "Bastion", "Sierra", "Tango", "Milo", "Rafale", "Corbeau", "Onyx", "Pirate",
            "Requin", "Sultan", "Atlas", "Titane", "Phénix", "Goliath", "Jaguar", "Kobra", "Lazare", "Moka", "Néo", "Oslo", "Panda", "Raptor",
            "Scorpion", "Turbo", "Ulysse", "Viking", "Wolf", "Xeno", "Yéti", "Zorro"
        };

        public readonly CityMap Map;
        public readonly List<RoyaleFighter> All = new List<RoyaleFighter>();
        public readonly List<RoyaleLoot> Loot = new List<RoyaleLoot>();
        public readonly List<Duel> Duels = new List<Duel>();
        public readonly List<RoyaleFighter> Queue = new List<RoyaleFighter>();
        public readonly List<ShotTrace> Shots = new List<ShotTrace>();
        public readonly List<string> News = new List<string>();
        public readonly MovementSettings Movement = new MovementSettings();
        public readonly int TeamSize;

        public Vector3 PlaneStart;
        public Vector3 PlaneDirection;
        public float PlaneTravel;
        public float PlaneLength;
        public float Time;
        public int Tick;
        public int Stage;
        public float StageTime;
        public Vector3 ZoneCenter;
        public float ZoneRadius = 570f;
        public Vector3 NextCenter;
        public float NextRadius;
        public bool Over;
        public int WinnerTeam = -1;

        // For the display: what the local player did.
        public int LocalHit;
        public float LocalHurt;
        public Vector3 LocalHurtFrom;

        private readonly System.Random random;
        private readonly Dictionary<int, List<RoyaleLoot>> lootCells = new Dictionary<int, List<RoyaleLoot>>();
        private Vector3 fromCenter;
        private float fromRadius;

        public RoyaleSim(int teamSize, int seed, int count = 60, CityMap map = null)
        {
            TeamSize = teamSize;
            random = new System.Random(seed);
            Map = map ?? new CityMap(1);
            for (int i = 0; i < count; i++)
            {
                bool mate = i > 0 && i / teamSize == 0;
                BotSettings level = mate ? new BotSettings() : i % 5 == 0 ? new BotSettings() : BotSettings.Easy();
                level.ViewDistance = 75f;
                RoyaleFighter f = new RoyaleFighter
                {
                    Index = i, Team = i / teamSize, World = Map.World.Share(),
                    Name = i == 0 ? "Toi" : Names[(i - 1) % Names.Length] + " [BOT]",
                    Brain = i == 0 ? null : new BotBrain(level, Map, seed + i)
                };
                f.Slots[0].Fill(Arsenal.Pistol);
                All.Add(f);
            }

            // The plane crosses the whole city, not far from its centre.
            float angle = Range(0f, 360f) * Mathf.Deg2Rad;
            PlaneDirection = new Vector3(Mathf.Sin(angle), 0f, Mathf.Cos(angle));
            Vector3 side = new Vector3(PlaneDirection.z, 0f, -PlaneDirection.x) * Range(-120f, 120f);
            PlaneLength = 1050f;
            PlaneStart = side - PlaneDirection * (PlaneLength * 0.5f) + Vector3.up * PlaneHeight;
            NextRadius = Stages[0, 2];
            NextCenter = PickCenter(Vector3.zero, CityMap.Half * 0.75f, NextRadius * 0.5f);
            ScatterLoot();
            for (int i = 1; i < count; i++)
            {
                All[i].Landing = Landing(All[i]);
            }

            foreach (RoyaleFighter f in All)
            {
                RidePlane(f);
            }
        }

        public RoyaleFighter Me
        {
            get { return All[0]; }
        }

        public bool DuelsOpen
        {
            get { return TeamSize == 1 && Stage < 3; }
        }

        /// <summary>Time before the zone moves; negative while it is moving.</summary>
        public float ZoneWait
        {
            get { return Stage >= Stages.GetLength(0) ? 0f : Stages[Stage, 0] - StageTime; }
        }

        public int AliveCount
        {
            get
            {
                int n = 0;
                foreach (RoyaleFighter f in All)
                {
                    n += f.Stage != FighterStage.Out ? 1 : 0;
                }

                return n;
            }
        }

        private float Range(float a, float b)
        {
            return a + (float)random.NextDouble() * (b - a);
        }

        private Vector3 PickCenter(Vector3 center, float limit, float reach)
        {
            float a = Range(0f, 360f) * Mathf.Deg2Rad;
            float r = Mathf.Sqrt(Range(0f, 1f)) * reach;
            Vector3 p = new Vector3(Mathf.Clamp(center.x + Mathf.Sin(a) * r, -limit, limit), 0f, Mathf.Clamp(center.z + Mathf.Cos(a) * r, -limit, limit));
            for (int i = 0; i < 20 && CityLand.Coast(p.x, p.z) < 25f; i++)
            {
                // Never in the sea: back towards the middle of the island.
                p *= 0.9f;
            }

            p.y = Map.Land.Height(p.x, p.z);
            return p;
        }

        private static float Flat(Vector3 a, Vector3 b)
        {
            float x = a.x - b.x;
            float z = a.z - b.z;
            return Mathf.Sqrt(x * x + z * z);
        }

        // ---------- Loot ----------

        private void ScatterLoot()
        {
            int[] weapons = { Arsenal.Rifle, Arsenal.Smg, Arsenal.Heavy, Arsenal.Shotgun, Arsenal.Rifle, Arsenal.Smg, Arsenal.Sniper, Arsenal.Heavy };
            foreach (Vector3 spot in Map.LootSpots)
            {
                double roll = random.NextDouble();
                if (roll < 0.24)
                {
                    int kind = weapons[random.Next(weapons.Length)];
                    Drop(kind, Arsenal.All[kind].Reserve / 2, spot);
                }
                else if (roll < 0.36)
                {
                    Drop((int)RoyaleLootKind.Ammo, 1, spot);
                }
                else if (roll < 0.48)
                {
                    Drop((int)RoyaleLootKind.Plate, 1 + random.Next(2), spot);
                }
                else if (roll < 0.72)
                {
                    Drop((int)RoyaleLootKind.Cash, 300 + random.Next(12) * 100, spot);
                }
            }
        }

        private static int LootCell(float x, float z)
        {
            return ((int)(x + 1000f) / 20) * 1000 + (int)(z + 1000f) / 20;
        }

        private void Drop(int kind, int amount, Vector3 position)
        {
            RoyaleLoot item = new RoyaleLoot { Kind = kind, Amount = amount, Position = position };
            Loot.Add(item);
            int key = LootCell(position.x, position.z);
            if (!lootCells.TryGetValue(key, out List<RoyaleLoot> list))
            {
                lootCells[key] = list = new List<RoyaleLoot>();
            }

            list.Add(item);
        }

        /// <summary>Loot around a point. The list is reused by the next call.</summary>
        public List<RoyaleLoot> LootNear(Vector3 p, float distance)
        {
            near.Clear();
            int reach = (int)(distance / 20f) + 1;
            for (int i = -reach; i <= reach; i++)
            {
                for (int j = -reach; j <= reach; j++)
                {
                    if (!lootCells.TryGetValue(LootCell(p.x, p.z) + i * 1000 + j, out List<RoyaleLoot> list))
                    {
                        continue;
                    }

                    foreach (RoyaleLoot item in list)
                    {
                        if (!item.Taken && (item.Position - p).sqrMagnitude < distance * distance)
                        {
                            near.Add(item);
                        }
                    }
                }
            }

            return near;
        }

        private readonly List<RoyaleLoot> near = new List<RoyaleLoot>();

        /// <summary>The weapon the player could swap for with the action button.</summary>
        public RoyaleLoot WeaponInReach(RoyaleFighter f)
        {
            RoyaleLoot best = null;
            float bestDistance = 2.2f;
            foreach (RoyaleLoot item in LootNear(f.Motor.Position, 2.2f))
            {
                float d = (item.Position - f.Motor.Position).magnitude;
                if (item.Kind < 6 && d < bestDistance)
                {
                    best = item;
                    bestDistance = d;
                }
            }

            return best;
        }

        private void Collect(RoyaleFighter f, bool use)
        {
            foreach (RoyaleLoot item in LootNear(f.Motor.Position, 1.7f))
            {
                if (item.Kind == (int)RoyaleLootKind.Cash)
                {
                    f.Cash += item.Amount;
                    item.Taken = true;
                }
                else if (item.Kind == (int)RoyaleLootKind.Plate && f.Plates < 6)
                {
                    f.Plates = Mathf.Min(6, f.Plates + item.Amount);
                    item.Taken = true;
                }
                else if (item.Kind == (int)RoyaleLootKind.Ammo && NeedsAmmo(f))
                {
                    GiveAmmo(f);
                    item.Taken = true;
                }
                else if (item.Kind < 6)
                {
                    TakeWeapon(f, item, false);
                }
            }

            RoyaleLoot weapon = use ? WeaponInReach(f) : null;
            if (weapon != null)
            {
                TakeWeapon(f, weapon, true);
            }
        }

        private static bool NeedsAmmo(RoyaleFighter f)
        {
            foreach (GunSlot slot in f.Slots)
            {
                if (slot.Kind >= 0 && slot.Reserve < Arsenal.All[slot.Kind].Reserve * 2)
                {
                    return true;
                }
            }

            return false;
        }

        private static void GiveAmmo(RoyaleFighter f)
        {
            foreach (GunSlot slot in f.Slots)
            {
                if (slot.Kind >= 0)
                {
                    int most = Arsenal.All[slot.Kind].Reserve * 2;
                    slot.Reserve = Mathf.Min(most, slot.Reserve + Arsenal.All[slot.Kind].Reserve / 2);
                }
            }
        }

        private void TakeWeapon(RoyaleFighter f, RoyaleLoot item, bool swap)
        {
            foreach (GunSlot slot in f.Slots)
            {
                if (slot.Kind == item.Kind)
                {
                    int most = Arsenal.All[item.Kind].Reserve * 2;
                    if (slot.Reserve < most)
                    {
                        slot.Reserve = Mathf.Min(most, slot.Reserve + item.Amount);
                        item.Taken = true;
                    }

                    return;
                }
            }

            int free = f.Slots[1].Kind < 0 ? 1 : f.Slots[0].Kind == Arsenal.Pistol ? 0 : f.Slots[1].Kind == Arsenal.Pistol ? 1 : -1;
            if (item.Kind == Arsenal.Pistol && free >= 0 && f.Slots[free].Kind == Arsenal.Pistol)
            {
                return;
            }

            if (free < 0)
            {
                if (!swap)
                {
                    return;
                }

                free = f.Active;
                Drop(f.Slots[free].Kind, f.Slots[free].Reserve, f.Motor.Position + Vector3.up * 0.02f);
            }

            f.Slots[free].Fill(item.Kind);
            f.Slots[free].Reserve = item.Amount;
            item.Taken = true;
            f.Active = free;
            f.SwapLeft = 0.45f;
        }

        // ---------- Plane and parachute ----------

        private void RidePlane(RoyaleFighter f)
        {
            Vector3 p = PlaneStart + PlaneDirection * PlaneTravel;
            f.Motor = f.Before = MotorState.Create(p, Movement);
            f.World.Teleport(p);
        }

        private void LeavePlane(RoyaleFighter f)
        {
            f.Stage = FighterStage.Falling;
            Vector3 side = new Vector3(PlaneDirection.z, 0f, -PlaneDirection.x);
            f.Motor.Position += side * Range(-6f, 6f) - Vector3.up * 5f;
            f.Before = f.Motor;
            f.Motor.Velocity = PlaneDirection * 25f;
            f.World.Teleport(f.Motor.Position);
            f.Brain?.Reset(Mathf.Atan2(PlaneDirection.x, PlaneDirection.z) * Mathf.Rad2Deg);
        }

        private Vector3 Landing(RoyaleFighter f)
        {
            if (f.Index % TeamSize != 0 && All[f.Index - 1].Brain != null)
            {
                return All[f.Index - 1].Landing;
            }

            // Somewhere the parachute can reach from the plane's line, close to a building.
            for (int i = 0; ; i++)
            {
                CityShell s = Map.Shells[random.Next(Map.Shells.Count)];
                Vector3 c = s.Center;
                Vector3 d = c - PlaneStart;
                float across = Mathf.Abs(d.x * PlaneDirection.z - d.z * PlaneDirection.x);
                if (across < 260f || i > 60)
                {
                    Vector3 p = Map.Node(Map.Nearest(new Vector3(c.x + Range(-20f, 20f), c.y, c.z + Range(-20f, 20f))));
                    return new Vector3(p.x, 0f, p.z);
                }
            }
        }

        private void Fly(RoyaleFighter f)
        {
            PlayerCommand cmd = f.Command;
            Vector3 forward = PlayerMotor.Forward(cmd.Yaw);
            Vector3 right = new Vector3(forward.z, 0f, -forward.x);
            Vector3 wish = forward * cmd.Move.y + right * cmd.Move.x;
            bool glide = f.Stage == FighterStage.Gliding;
            // Looking down makes you dive faster and go less far.
            float dive = Mathf.Clamp01(cmd.Pitch / 70f);
            Vector3 speed = wish * (glide ? 15f : Mathf.Lerp(26f, 12f, dive));
            speed.y = glide ? -Mathf.Lerp(5.5f, 10f, dive) : -Mathf.Lerp(28f, 52f, dive);
            f.Motor.Velocity = Vector3.MoveTowards(f.Motor.Velocity, speed, (glide ? 40f : 30f) * Dt);
            f.World.Teleport(f.Motor.Position);
            f.World.SetHeight(f.Motor.Height);
            MoveResult hit = f.World.Move(f.Motor.Velocity * Dt);
            f.Motor.Position = f.World.Position;

            PlayerButtons pressed = cmd.Buttons & ~f.Motor.PreviousButtons;
            f.Motor.PreviousButtons = cmd.Buttons;
            float floor = f.Motor.Position.y - f.World.FloorUnder(f.Motor.Position + Vector3.up * 0.1f);
            if (!glide && ((pressed & PlayerButtons.Jump) != 0 && Time > 1f || floor < 45f))
            {
                f.Stage = FighterStage.Gliding;
            }

            if (hit.Below || floor < 0.15f)
            {
                f.Stage = FighterStage.Ground;
                f.Motor.Velocity = Vector3.zero;
                f.Motor.Mode = MotorMode.Air;
                f.Brain?.Reset(cmd.Yaw);
                f.GoalLeft = 0f;
            }
        }

        // ---------- One tick ----------

        /// <param name="mine">What the local player does; ignored when bots play alone.</param>
        public void Step(PlayerCommand mine)
        {
            Tick++;
            Time += Dt;
            StepPlane();
            StepZone();
            foreach (RoyaleFighter f in All)
            {
                f.Before = f.Motor;
                if (f.Stage == FighterStage.Plane)
                {
                    RidePlane(f);
                    bool jump = f.Brain == null ? (mine.Buttons & PlayerButtons.Jump) != 0 && PlaneTravel > 80f : ShouldJump(f);
                    if (jump || PlaneTravel > PlaneLength - 90f)
                    {
                        LeavePlane(f);
                    }

                    continue;
                }

                if (!f.Fights && !f.InSky)
                {
                    continue;
                }

                // Bots far from the player think and move four times less often.
                float dt = Dt;
                if (f.Brain != null && f.Fights && Flat(f.Motor.Position, Me.Motor.Position) > 130f)
                {
                    if ((Tick + f.Index) % 4 != 0)
                    {
                        continue;
                    }

                    dt = Dt * 4f;
                }

                f.Command = f.Brain == null ? mine : f.InSky ? FlyCommand(f) : BotCommand(f, dt);
                if (f.InSky)
                {
                    Fly(f);
                    continue;
                }

                StepGround(f, dt);
            }

            StepDuels();
            CheckWinner();
        }

        private void StepPlane()
        {
            if (PlaneTravel < PlaneLength + 600f)
            {
                PlaneTravel += PlaneSpeed * Dt;
            }
        }

        private void StepGround(RoyaleFighter f, float dt)
        {
            PlayerCommand cmd = f.Command;
            Duel duel = f.Stage == FighterStage.Duel ? DuelOf(f) : null;
            if (Over || (duel != null && duel.Countdown > 0f))
            {
                cmd.Move = Vector2.zero;
                cmd.Buttons = PlayerButtons.None;
            }

            PlayerButtons pressed = cmd.Buttons & ~f.Motor.PreviousButtons;
            if (duel == null)
            {
                if ((Tick + f.Index) % 6 < (int)Mathf.Round(dt / Dt) || (pressed & PlayerButtons.Use) != 0)
                {
                    Collect(f, (pressed & PlayerButtons.Use) != 0);
                }

                if ((pressed & PlayerButtons.Swap) != 0 && f.Slots[1 - f.Active].Kind >= 0)
                {
                    f.Slots[f.Active].State.ReloadLeft = 0f;
                    f.Active = 1 - f.Active;
                    f.SwapLeft = 0.45f;
                }

                if ((pressed & PlayerButtons.Heal) != 0 && f.PlateLeft <= 0f && f.Plates > 0 && f.Armor < MaxArmor)
                {
                    f.PlateLeft = PlateTime;
                    f.Gun.State.ReloadLeft = 0f;
                }
            }

            PlayerMotor.Step(ref f.Motor, cmd, Movement, f.World, dt);
            f.SwapLeft = Mathf.Max(0f, f.SwapLeft - dt);
            f.RadarLeft = Mathf.Max(0f, f.RadarLeft - dt);
            f.SeenLeft = Mathf.Max(0f, f.SeenLeft - dt);
            f.SinceDamage += dt;
            if (f.SinceDamage > 5f && f.Health < 100f)
            {
                f.Health = Mathf.Min(100f, f.Health + 28f * dt);
            }

            if (f.PlateLeft > 0f)
            {
                f.PlateLeft -= dt;
                if (f.PlateLeft <= 0f)
                {
                    f.Plates--;
                    f.Armor = Mathf.Min(MaxArmor, f.Armor + 50f);
                }
            }

            StepGun(f, cmd, dt);
            if (duel == null && Flat(f.Motor.Position, ZoneCenter) > ZoneRadius && !Over)
            {
                f.Health -= Stages[Mathf.Min(Stage, 5), 3] * dt;
                f.SinceDamage = 0f;
                if (f.Health <= 0f)
                {
                    Kill(null, f, false);
                }
            }
        }

        private void StepGun(RoyaleFighter f, PlayerCommand cmd, float dt)
        {
            GunSlot gun = f.Gun;
            Firearm arm = Arsenal.All[gun.Kind];
            if (f.SwapLeft > 0f || f.PlateLeft > 0f)
            {
                cmd.Buttons &= ~(PlayerButtons.Fire | PlayerButtons.Aim | PlayerButtons.Reload);
            }

            if (gun.Reserve <= 0)
            {
                cmd.Buttons &= ~PlayerButtons.Reload;
                if (gun.State.Ammo == 0)
                {
                    cmd.Buttons &= ~PlayerButtons.Fire;
                }
            }

            bool grounded = f.Motor.Mode == MotorMode.Ground || f.Motor.Mode == MotorMode.Slide;
            float spread = WeaponLogic.Spread(gun.State, arm.Stats, f.Motor.HorizontalSpeed, grounded);
            int before = gun.State.Ammo;
            bool fired = WeaponLogic.Step(ref gun.State, cmd, arm.Stats, dt);
            if (gun.State.Ammo > before)
            {
                int taken = Mathf.Min(gun.Reserve, gun.State.Ammo - before);
                gun.State.Ammo = before + taken;
                gun.Reserve -= f.Stage == FighterStage.Duel ? 0 : taken;
            }

            if (!fired)
            {
                return;
            }

            f.SeenLeft = 1.6f;
            for (int i = 0; i < arm.Pellets; i++)
            {
                Fire(f, arm, cmd, WeaponLogic.SpreadOffset(cmd.Tick * 16 + i, spread));
            }

            WeaponLogic.AddRecoil(ref gun.State, arm.Stats);
        }

        private void Fire(RoyaleFighter f, Firearm arm, in PlayerCommand cmd, Vector2 offset)
        {
            Vector3 direction = PlayerMotor.Direction(cmd.Yaw + offset.x, cmd.Pitch + offset.y);
            Vector3 eye = f.Eye;
            float distance = f.World.Cast(eye, eye + direction * arm.Stats.MaxRange) * arm.Stats.MaxRange;
            RoyaleFighter victim = null;
            bool head = false;
            foreach (RoyaleFighter other in All)
            {
                if (other == f || !(other.Fights || other.Stage == FighterStage.Gliding))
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

            Shots.Add(new ShotTrace { Who = f.Index, Kind = f.Gun.Kind, End = eye + direction * distance, Flesh = victim != null });
            // Bullets stop on team-mates but do not hurt them.
            if (victim != null && (victim.Team != f.Team) && !Over)
            {
                float damage = arm.Stats.DamageAt(distance) * (head ? arm.HeadBonus : 1f);
                // The first match must be fun: bots do not hit as hard as a player.
                Hurt(f, victim, f.Brain != null && victim.Brain == null ? damage * 0.6f : damage, head);
            }
        }

        /// <summary>Distance to the body, seen as a vertical cylinder with the head on top.</summary>
        private static float HitAt(RoyaleFighter target, Vector3 eye, Vector3 direction, out bool head)
        {
            const float Radius = 0.32f;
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
            head = y > top - 0.33f;
            return y < 0f || y > top || (head && x * x + z * z > 0.04f) ? float.MaxValue : distance;
        }

        private void Hurt(RoyaleFighter from, RoyaleFighter victim, float damage, bool head)
        {
            float absorbed = Mathf.Min(victim.Armor, damage);
            victim.Armor -= absorbed;
            victim.Health -= damage - absorbed;
            victim.SinceDamage = 0f;
            victim.LastAttacker = from.Index;
            victim.Brain?.OnDamaged(from.Motor.Position);
            if (victim == Me)
            {
                LocalHurt += damage;
                LocalHurtFrom = from.Motor.Position;
            }

            bool dead = victim.Health <= 0f;
            if (from == Me)
            {
                LocalHit = Math.Max(LocalHit, dead ? 4 : head ? 3 : absorbed > 0f ? 2 : 1);
            }

            if (dead)
            {
                Kill(from, victim, head);
            }
        }

        // ---------- Death, duel, shop ----------

        private void Kill(RoyaleFighter from, RoyaleFighter victim, bool head)
        {
            if (from != null)
            {
                from.Kills++;
                News.Add("K|" + from.Name + "|" + from.Gun.Kind + (head ? "h" : "") + "|" + victim.Name);
            }
            else
            {
                News.Add("K|La zone|z|" + victim.Name);
            }

            victim.Health = 0f;
            victim.Armor = 0f;
            if (victim.Stage == FighterStage.Duel)
            {
                Duel duel = DuelOf(victim);
                EndDuel(duel, duel.A == victim ? duel.B : duel.A);
                return;
            }

            Vector3 at = victim.Motor.Position;
            for (int i = 0; i < 2; i++)
            {
                GunSlot slot = victim.Slots[i];
                if (slot.Kind > 0)
                {
                    Drop(slot.Kind, Mathf.Max(slot.Reserve, Arsenal.All[slot.Kind].Stats.MagazineSize), at + new Vector3(i * 0.7f - 0.35f, 0.02f, 0.2f));
                }

                slot.Kind = -1;
            }

            Drop((int)RoyaleLootKind.Cash, 500 + victim.Cash, at + new Vector3(0f, 0.02f, -0.6f));
            if (victim.Plates > 0)
            {
                Drop((int)RoyaleLootKind.Plate, victim.Plates, at + new Vector3(0.5f, 0.02f, -0.3f));
            }

            victim.Cash = victim.Plates = 0;
            victim.PlateLeft = 0f;
            victim.Slots[0].Fill(Arsenal.Pistol);
            victim.Active = 0;
            if (DuelsOpen && !victim.DuelUsed && !Over)
            {
                victim.Stage = FighterStage.Waiting;
                victim.DuelUsed = true;
                Queue.Add(victim);
            }
            else
            {
                // In duo the mate can still pay for a return.
                SetOut(victim);
            }
        }

        private void SetOut(RoyaleFighter f)
        {
            f.Place = AliveTeams();
            f.Stage = FighterStage.Out;
        }

        public int AliveTeams()
        {
            int teams = 0;
            int last = -1;
            // Team-mates follow each other in the list.
            foreach (RoyaleFighter f in All)
            {
                if (f.Stage != FighterStage.Out && f.Team != last)
                {
                    teams++;
                    last = f.Team;
                }
            }

            return teams;
        }

        public Duel DuelOf(RoyaleFighter f)
        {
            foreach (Duel d in Duels)
            {
                if (d.A == f || d.B == f)
                {
                    return d;
                }
            }

            return null;
        }

        private float queueTime;

        private void StepDuels()
        {
            queueTime = Queue.Count == 1 ? queueTime + Dt : 0f;
            if (Queue.Count == 1 && queueTime > 12f)
            {
                News.Add("I|Personne en face : " + Queue[0].Name + " repart");
                ComeBack(Queue[0]);
                Queue.RemoveAt(0);
            }

            // The local player never waits behind bots.
            if (Queue.Count > 2 && Queue.IndexOf(Me) > 1)
            {
                Queue.Remove(Me);
                Queue.Insert(0, Me);
            }

            for (int arena = 0; arena < 2 && Queue.Count >= 2; arena++)
            {
                if (Duels.Exists(d => d.Arena == arena))
                {
                    continue;
                }

                Duel duel = new Duel { Arena = arena, A = Queue[0], B = Queue[1] };
                Queue.RemoveRange(0, 2);
                Duels.Add(duel);
                int kind = random.Next(5);
                for (int i = 0; i < 2; i++)
                {
                    RoyaleFighter f = i == 0 ? duel.A : duel.B;
                    Vector3 p = Map.ArenaSpawns[arena * 2 + i];
                    f.Motor = f.Before = MotorState.Create(p, Movement);
                    f.World.Teleport(p);
                    f.Health = 100f;
                    f.Armor = 0f;
                    f.Slots[0].Fill(kind);
                    f.Slots[1].Kind = -1;
                    f.Active = 0;
                    f.Stage = FighterStage.Duel;
                    f.Target = null;
                    f.Brain?.Reset(i == 0 ? 90f : 270f);
                    f.GoalLeft = 0f;
                }
            }

            for (int i = Duels.Count - 1; i >= 0; i--)
            {
                Duel d = Duels[i];
                if (d.Countdown > 0f)
                {
                    d.Countdown -= Dt;
                    continue;
                }

                d.Left -= Dt;
                if (d.Left <= 0f)
                {
                    // Out of time: the healthier one wins.
                    RoyaleFighter winner = d.A.Health > d.B.Health || (d.A.Health == d.B.Health && random.Next(2) == 0) ? d.A : d.B;
                    EndDuel(d, winner);
                }
            }
        }

        private void EndDuel(Duel duel, RoyaleFighter winner)
        {
            RoyaleFighter loser = duel.A == winner ? duel.B : duel.A;
            Duels.Remove(duel);
            SetOut(loser);
            News.Add("I|" + winner.Name + " gagne son duel et repart");
            ComeBack(winner);
        }

        /// <summary>Back in the match under a parachute, inside the zone.</summary>
        private void ComeBack(RoyaleFighter f)
        {
            Vector3 p = PickCenter(NextCenter, CityMap.Half - 30f, Mathf.Max(25f, NextRadius * 0.8f)) + Vector3.up * 170f;
            f.Motor = f.Before = MotorState.Create(p, Movement);
            f.World.Teleport(p);
            f.Health = 100f;
            f.Armor = 0f;
            f.Slots[0].Fill(Arsenal.Pistol);
            f.Slots[1].Kind = -1;
            f.Active = 0;
            f.Stage = FighterStage.Falling;
            f.SinceDamage = 10f;
            Vector3 land = Map.Node(Map.Nearest(new Vector3(p.x + Range(-40f, 40f), p.y - 170f, p.z + Range(-40f, 40f))));
            f.Landing = new Vector3(land.x, 0f, land.z);
            f.Brain?.Reset(0f);
        }

        public bool AtShop(RoyaleFighter f)
        {
            foreach (Vector3 s in Map.Shops)
            {
                if ((s - f.Motor.Position).magnitude < 3.2f)
                {
                    return f.Stage == FighterStage.Ground;
                }
            }

            return false;
        }

        public RoyaleFighter LostMate(RoyaleFighter f)
        {
            for (int i = f.Team * TeamSize; i < (f.Team + 1) * TeamSize && i < All.Count; i++)
            {
                if (All[i] != f && All[i].Stage == FighterStage.Out)
                {
                    return All[i];
                }
            }

            return null;
        }

        /// <param name="item">0 mate, 1 plate, 2 ammunition, 3 radar.</param>
        public bool Buy(RoyaleFighter f, int item)
        {
            int[] prices = { MatePrice, PlatePrice, AmmoPrice, RadarPrice };
            if (!AtShop(f) || Over || f.Cash < prices[item])
            {
                return false;
            }

            RoyaleFighter mate = LostMate(f);
            if ((item == 0 && mate == null) || (item == 1 && f.Plates >= 6))
            {
                return false;
            }

            f.Cash -= prices[item];
            switch (item)
            {
                case 0:
                    ComeBack(mate);
                    News.Add("I|" + f.Name + " ramène " + mate.Name);
                    break;
                case 1:
                    f.Plates = Mathf.Min(6, f.Plates + 2);
                    break;
                case 2:
                    GiveAmmo(f);
                    GiveAmmo(f);
                    break;
                default:
                    f.RadarLeft = 25f;
                    break;
            }

            return true;
        }

        private void CheckWinner()
        {
            if (Over || AliveTeams() > 1)
            {
                return;
            }

            Over = true;
            foreach (RoyaleFighter f in All)
            {
                if (f.Stage != FighterStage.Out)
                {
                    WinnerTeam = f.Team;
                    f.Place = 1;
                }
            }

            foreach (RoyaleFighter f in All)
            {
                f.Place = f.Team == WinnerTeam ? 1 : f.Place;
            }
        }

        // ---------- Zone ----------

        private void StepZone()
        {
            if (PlaneTravel < PlaneLength || Stage >= Stages.GetLength(0) || Over)
            {
                return;
            }

            if (StageTime == 0f)
            {
                fromCenter = ZoneCenter;
                fromRadius = ZoneRadius;
            }

            StageTime += Dt;
            float moving = StageTime - Stages[Stage, 0];
            if (moving <= 0f)
            {
                return;
            }

            float t = moving / Stages[Stage, 1];
            ZoneCenter = Vector3.Lerp(fromCenter, NextCenter, t);
            ZoneRadius = Mathf.Lerp(fromRadius, NextRadius, t);
            if (t < 1f)
            {
                return;
            }

            Stage++;
            StageTime = 0f;
            if (Stage < Stages.GetLength(0))
            {
                NextRadius = Stages[Stage, 2];
                NextCenter = PickCenter(ZoneCenter, CityMap.Half * 0.9f, ZoneRadius - NextRadius);
            }

            // No more way back: those still waiting are out.
            if (!DuelsOpen)
            {
                foreach (RoyaleFighter f in Queue)
                {
                    SetOut(f);
                }

                Queue.Clear();
            }
        }

        // ---------- Bots ----------

        private bool ShouldJump(RoyaleFighter f)
        {
            Vector3 d = f.Landing - f.Motor.Position;
            float ahead = d.x * PlaneDirection.x + d.z * PlaneDirection.z;
            // Bots of the player's team jump with them.
            if (f.Team == 0)
            {
                f.Landing = Me.Motor.Position;
                return Me.Stage != FighterStage.Plane && Tick % 40 == 0;
            }

            return ahead < 60f + f.Index % 7 * 8f && PlaneTravel > 90f;
        }

        private PlayerCommand FlyCommand(RoyaleFighter f)
        {
            Vector3 to = f.Team == 0 && TeamSize > 1 ? Me.Motor.Position + new Vector3(4f, 0f, 4f) : f.Landing;
            Vector3 d = to - f.Motor.Position;
            float distance = Flat(to, f.Motor.Position);
            return new PlayerCommand
            {
                Tick = Tick, Yaw = Mathf.Atan2(d.x, d.z) * Mathf.Rad2Deg, Pitch = distance < 30f ? 70f : 0f,
                Move = new Vector2(0f, Mathf.Clamp01(distance / 6f))
            };
        }

        private PlayerCommand BotCommand(RoyaleFighter f, float dt)
        {
            bool slow = dt > Dt;
            if (slow || (Tick + f.Index) % 8 == 0 || (f.Target != null && !f.Target.Fights))
            {
                f.Target = FindTarget(f);
            }

            // Outside the zone, running matters more than shooting at someone far away.
            if (f.Target != null && f.Stage == FighterStage.Ground && Flat(f.Motor.Position, ZoneCenter) > ZoneRadius
                && Flat(f.Target.Motor.Position, f.Motor.Position) > 12f)
            {
                f.Target = null;
            }

            f.GoalLeft -= dt;
            if (f.Stage == FighterStage.Duel)
            {
                if (f.GoalLeft <= 0f)
                {
                    Duel duel = DuelOf(f);
                    f.GoalLeft = 2f;
                    f.Brain.SetObjective((duel.A == f ? duel.B : duel.A).Motor.Position);
                }
            }
            else if (f.GoalLeft <= 0f || Flat(f.Goal, f.Motor.Position) < 1.5f)
            {
                ChooseGoal(f);
                f.Brain.SetObjective(f.Goal);
            }

            BotSenses senses = new BotSenses { Motor = f.Motor, Weapon = f.Gun.State, TargetVisible = f.Target != null };
            if (f.Target != null)
            {
                senses.TargetPoint = f.Target.Chest;
            }

            PlayerCommand cmd = f.Brain.Think(senses, Tick + f.Index * 7, dt);
            if (Arsenal.All[f.Gun.Kind].Stats.MagazineSize < 13 && f.Gun.State.Ammo > 1)
            {
                // The brain reloads below 12 rounds: too early for small magazines.
                cmd.Buttons &= ~PlayerButtons.Reload;
            }

            if (!Arsenal.All[f.Gun.Kind].Stats.Automatic && Tick / 4 % 5 != 0)
            {
                cmd.Buttons &= ~PlayerButtons.Fire;
            }

            if (!f.Brain.InFight && f.Armor < 101f && f.Plates > 0 && f.PlateLeft <= 0f)
            {
                cmd.Buttons |= PlayerButtons.Heal;
            }

            GunSlot other = f.Slots[1 - f.Active];
            bool empty = f.Gun.State.Ammo == 0 && f.Gun.Reserve == 0;
            if (other.Kind >= 0 && ((f.Gun.Kind == Arsenal.Pistol && other.Kind != Arsenal.Pistol && other.State.Ammo > 0) || (empty && other.State.Ammo > 0)))
            {
                cmd.Buttons |= PlayerButtons.Swap;
            }

            return cmd;
        }

        private RoyaleFighter FindTarget(RoyaleFighter f)
        {
            RoyaleFighter best = null;
            float bestDistance = 75f;
            foreach (RoyaleFighter other in All)
            {
                if (other.Team == f.Team || !other.Fights || (other.Stage == FighterStage.Duel) != (f.Stage == FighterStage.Duel))
                {
                    continue;
                }

                float distance = (other.Motor.Position - f.Motor.Position).magnitude;
                if (distance < bestDistance && f.Brain.CanSee(f.Eye, other.Chest) && !f.World.Blocked(f.Eye, other.Chest))
                {
                    best = other;
                    bestDistance = distance;
                }
            }

            return best;
        }

        private void ChooseGoal(RoyaleFighter f)
        {
            Vector3 p = f.Motor.Position;
            f.GoalLeft = Range(9f, 14f);
            // The zone first.
            float missing = Flat(p, NextCenter) - NextRadius;
            if (Flat(p, ZoneCenter) > ZoneRadius - 12f || (missing > 0f && ZoneWait < 20f + missing / 5f))
            {
                float r = Range(0f, Mathf.Max(4f, NextRadius * 0.75f));
                f.Goal = InsideZone(NextCenter, r);
                return;
            }

            RoyaleFighter mate = TeamSize > 1 ? All[f.Index ^ 1] : null;
            if (mate != null && mate.Stage == FighterStage.Out && f.Cash >= MatePrice)
            {
                if (AtShop(f))
                {
                    Buy(f, 0);
                }

                f.Goal = NearestShop(p);
                return;
            }

            bool armed = f.Slots[0].Kind > 0 || f.Slots[1].Kind > 0;
            RoyaleLoot best = null;
            float bestScore = armed ? 30f : 75f;
            bool follower = mate != null && mate.Alive && f.Index % 2 == 1;
            if (follower && Flat(p, mate.Motor.Position) > (armed ? 16f : 45f) && mate.Stage == FighterStage.Ground)
            {
                f.Goal = Reachable(mate.Motor.Position);
                f.GoalLeft = 2.5f;
                return;
            }

            foreach (RoyaleLoot item in LootNear(p, bestScore))
            {
                bool wanted = item.Kind < 6 ? !armed && item.Kind != 0 : item.Kind == 7 ? f.Plates < 4 : item.Kind == 8 || (armed && NeedsAmmo(f));
                float score = (item.Position - p).magnitude + Mathf.Abs(item.Position.y - p.y) * 3f;
                if (wanted && score < bestScore)
                {
                    best = item;
                    bestScore = score;
                }
            }

            if (best != null)
            {
                // The brain walks between points: the item itself is picked up on the way or not.
                f.Goal = Reachable(best.Position);
                if (Flat(f.Goal, p) > 1.5f || random.Next(2) == 0)
                {
                    if (Flat(f.Goal, p) <= 1.5f)
                    {
                        TakeReachable(f, best);
                    }

                    return;
                }
            }

            f.Goal = InsideZone(p, 90f);
        }

        private void TakeReachable(RoyaleFighter f, RoyaleLoot item)
        {
            if ((item.Position - f.Motor.Position).magnitude > 4f)
            {
                return;
            }

            Vector3 keep = f.Motor.Position;
            f.Motor.Position = item.Position;
            Collect(f, false);
            f.Motor.Position = keep;
        }

        private Vector3 Reachable(Vector3 p)
        {
            return Map.Node(Map.Nearest(p));
        }

        private Vector3 InsideZone(Vector3 around, float reach)
        {
            Vector3 p = around;
            for (int i = 0; i < 8; i++)
            {
                p = PickCenter(around, CityMap.Half - 5f, reach);
                if (Flat(p, ZoneCenter) < ZoneRadius * 0.9f)
                {
                    break;
                }
            }

            p.y += random.Next(3) == 0 ? CityMap.Storey : 0f;
            return Reachable(p);
        }

        private Vector3 NearestShop(Vector3 p)
        {
            Vector3 best = Map.Shops[0];
            foreach (Vector3 s in Map.Shops)
            {
                best = Flat(s, p) < Flat(best, p) ? s : best;
            }

            return Reachable(best);
        }
    }
}
