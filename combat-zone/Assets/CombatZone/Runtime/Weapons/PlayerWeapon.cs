using UnityEngine;

namespace CombatZone
{
    /// <summary>Runs the weapon rules, casts the shots and shows their effects.</summary>
    public class PlayerWeapon : MonoBehaviour
    {
        public WeaponData Data;
        public ShotEffects Effects;
        public Transform Model;
        public Transform Muzzle;
        public Vector3 HipPosition = new Vector3(0.22f, -0.2f, 0.45f);
        public Vector3 AimPosition = new Vector3(0f, -0.135f, 0.38f);

        // Only the local player hears the hit confirmation and their own reload.
        public bool IsLocal = true;

        private readonly RaycastHit[] hits = new RaycastHit[16];
        private WeaponState state;
        private float kick;
        // Set by the battle royale when a better weapon is found.
        private WeaponStats stats;

        public CombatActor Owner { get; set; }

        public WeaponStats Stats
        {
            get { return stats ?? Data.Stats; }
        }

        public WeaponState State
        {
            get { return state; }
        }

        public float CurrentSpread { get; private set; }
        public float LastHitTime { get; private set; } = -10f;
        public bool LastHitCritical { get; private set; }

        private void Awake()
        {
            state = WeaponState.Create(Stats);
        }

        public void SetStats(WeaponStats value)
        {
            if (stats != value)
            {
                stats = value;
                Refill();
            }
        }

        public void Refill()
        {
            state = WeaponState.Create(Stats);
        }

        public void Step(in PlayerCommand cmd, in MotorState motor, float dt)
        {
            bool grounded = motor.Mode == MotorMode.Ground || motor.Mode == MotorMode.Slide;
            CurrentSpread = WeaponLogic.Spread(state, Stats, motor.HorizontalSpeed, grounded);

            bool wasReloading = state.Reloading;
            if (WeaponLogic.Step(ref state, cmd, Stats, dt))
            {
                Fire(cmd, motor);
                WeaponLogic.AddRecoil(ref state, Stats);
            }

            if (IsLocal && wasReloading != state.Reloading)
            {
                Effects.PlayReload();
            }
        }

        /// <summary>
        /// When the player pulls the view against the recoil, that movement cancels the recoil
        /// first. Otherwise the view would drop too low once the recoil recovers.
        /// Input and result: x = yaw, y = pitch (positive = up).
        /// </summary>
        public Vector2 AbsorbRecoil(Vector2 look)
        {
            Vector2 recoil = state.Recoil;
            look.x = Absorb(ref recoil.x, look.x);
            look.y = Absorb(ref recoil.y, look.y);
            state.Recoil = recoil;
            return look;
        }

        private static float Absorb(ref float recoil, float look)
        {
            if (recoil * look >= 0f)
            {
                return look;
            }

            float used = Mathf.Min(Mathf.Abs(recoil), Mathf.Abs(look)) * Mathf.Sign(look);
            recoil += used;
            return look - used;
        }

        private void Fire(in PlayerCommand cmd, in MotorState motor)
        {
            Vector2 offset = WeaponLogic.SpreadOffset(cmd.Tick, CurrentSpread);
            Vector3 origin = motor.Position + Vector3.up * motor.EyeHeight;
            Vector3 direction = PlayerMotor.Direction(cmd.Yaw + offset.x, cmd.Pitch + offset.y);
            Vector3 end = origin + direction * Stats.MaxRange;

            bool hasHit = FindFirstHit(origin, direction, out RaycastHit hit);
            if (hasHit)
            {
                end = hit.point;
                ApplyDamage(hit, direction);
            }

            kick = 1f;
            Effects.PlayShot(Muzzle.position, end, hasHit, IsLocal);
        }

        /// <summary>Hitboxes are triggers, so they are included here; the shooter's own are skipped.</summary>
        private bool FindFirstHit(Vector3 origin, Vector3 direction, out RaycastHit first)
        {
            first = default;
            float nearest = float.MaxValue;
            int count = Physics.RaycastNonAlloc(origin, direction, hits, Stats.MaxRange,
                Physics.DefaultRaycastLayers, QueryTriggerInteraction.Collide);

            for (int i = 0; i < count; i++)
            {
                if (hits[i].distance < nearest && hits[i].collider.GetComponentInParent<CombatActor>() != Owner)
                {
                    nearest = hits[i].distance;
                    first = hits[i];
                }
            }

            return nearest < float.MaxValue;
        }

        private void ApplyDamage(RaycastHit hit, Vector3 direction)
        {
            IDamageable target = hit.collider.GetComponentInParent<IDamageable>();
            // No friendly fire.
            if (target == null || (target is CombatActor other && other.Team == Owner.Team))
            {
                return;
            }

            bool critical = hit.collider.TryGetComponent(out Hitbox hitbox);
            DamageInfo info = new DamageInfo
            {
                Amount = Stats.DamageAt(hit.distance) * (critical ? hitbox.Multiplier : 1f),
                Point = hit.point,
                Direction = direction,
                Critical = critical,
                Attacker = Owner
            };

            target.TakeDamage(info);
            if (!IsLocal)
            {
                return;
            }

            LastHitTime = Time.time;
            LastHitCritical = critical;
            Effects.PlayHit(critical);
        }

        private void LateUpdate()
        {
            kick = Mathf.MoveTowards(kick, 0f, Time.deltaTime * 9f);
            float reload = state.Reloading ? Mathf.Sin(Mathf.PI * state.ReloadLeft / Stats.ReloadTime) : 0f;

            Vector3 position = Vector3.Lerp(HipPosition, AimPosition, state.AimBlend);
            position.z -= kick * 0.05f;
            position.y -= reload * 0.18f;
            Model.localPosition = position;
            Model.localRotation = Quaternion.Euler(reload * 35f - kick * 1.5f, 0f, reload * 20f);
        }
    }
}
