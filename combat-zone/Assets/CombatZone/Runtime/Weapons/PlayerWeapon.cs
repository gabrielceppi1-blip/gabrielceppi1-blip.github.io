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

        private WeaponState state;
        private float kick;

        public WeaponStats Stats
        {
            get { return Data.Stats; }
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

            if (wasReloading != state.Reloading)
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

            // The player is on the "Ignore Raycast" layer, so a shot never hits its shooter.
            bool hasHit = Physics.Raycast(origin, direction, out RaycastHit hit, Stats.MaxRange,
                Physics.DefaultRaycastLayers, QueryTriggerInteraction.Ignore);

            if (hasHit)
            {
                end = hit.point;
                ApplyDamage(hit, direction);
            }

            kick = 1f;
            Effects.PlayShot(Muzzle.position, end, hasHit);
        }

        private void ApplyDamage(RaycastHit hit, Vector3 direction)
        {
            IDamageable target = hit.collider.GetComponentInParent<IDamageable>();
            if (target == null)
            {
                return;
            }

            bool critical = hit.collider.TryGetComponent(out Hitbox hitbox);
            DamageInfo info = new DamageInfo
            {
                Amount = Stats.DamageAt(hit.distance) * (critical ? hitbox.Multiplier : 1f),
                Point = hit.point,
                Direction = direction,
                Critical = critical
            };

            target.TakeDamage(info);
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
