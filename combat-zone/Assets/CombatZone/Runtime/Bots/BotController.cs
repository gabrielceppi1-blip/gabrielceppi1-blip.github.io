using UnityEngine;

namespace CombatZone
{
    /// <summary>Gives a bot its eyes, and sends the decisions of its brain to its actor.</summary>
    [RequireComponent(typeof(CombatActor))]
    public class BotController : MonoBehaviour
    {
        private const int LookEveryTicks = 6;
        private const int GuideEveryTicks = 60;

        public BotConfig Config;
        public BattleDirector Match;
        public int Seed;

        private CombatActor actor;
        private BotBrain brain;
        private CombatActor target;
        private int tick;

        private void Awake()
        {
            actor = GetComponent<CombatActor>();
            brain = new BotBrain(Config.Settings, Match.CreateNavMap(), Seed);
            actor.Spawned += OnSpawned;
            actor.Damaged += OnDamaged;
            // Bots do not all look around during the same tick.
            tick = Seed;
        }

        private void OnDestroy()
        {
            actor.Spawned -= OnSpawned;
            actor.Damaged -= OnDamaged;
        }

        private void FixedUpdate()
        {
            tick++;
            if (!actor.Alive || actor.Frozen)
            {
                return;
            }

            if (tick % LookEveryTicks == 0 || (target != null && !target.Alive))
            {
                target = FindTarget();
            }

            if (tick % GuideEveryTicks == 0)
            {
                Match.Guide(actor, brain);
            }

            BotSenses senses = new BotSenses
            {
                Motor = actor.Motor,
                Weapon = actor.Weapon.State,
                TargetVisible = target != null,
                TargetPoint = target != null ? target.ChestPosition : Vector3.zero
            };

            PlayerCommand cmd = brain.Think(senses, tick, CombatActor.TickTime);
            cmd.Buttons |= Match.ExtraButtons(actor, brain.InFight);
            actor.Step(cmd);
        }

        private CombatActor FindTarget()
        {
            CombatActor best = null;
            float bestDistance = float.MaxValue;
            Vector3 eye = actor.EyePosition;

            foreach (CombatActor other in Match.Actors)
            {
                if (other.Team == actor.Team || !other.Alive)
                {
                    continue;
                }

                Vector3 point = other.ChestPosition;
                float distance = (point - eye).magnitude;
                if (distance < bestDistance && brain.CanSee(eye, point) && HasLineOfSight(eye, point))
                {
                    bestDistance = distance;
                    best = other;
                }
            }

            return best;
        }

        private static bool HasLineOfSight(Vector3 from, Vector3 to)
        {
            // Bodies are not on the default ray layers and hitboxes are triggers: only walls block.
            return !Physics.Linecast(from, to, Physics.DefaultRaycastLayers, QueryTriggerInteraction.Ignore);
        }

        private void OnSpawned(CombatActor spawned)
        {
            target = null;
            brain.Reset(spawned.SpawnYaw);
        }

        private void OnDamaged(CombatActor hurt, DamageInfo info)
        {
            if (info.Attacker != null)
            {
                brain.OnDamaged(info.Attacker.Motor.Position);
            }
        }
    }
}
