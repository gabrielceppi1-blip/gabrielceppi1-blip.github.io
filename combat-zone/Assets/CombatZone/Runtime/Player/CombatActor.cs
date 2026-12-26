using System;
using UnityEngine;

namespace CombatZone
{
    /// <summary>
    /// Anyone who fights: the player or a bot. Both are driven by the same PlayerCommand,
    /// so a bot cannot move or shoot in a way a player could not.
    /// </summary>
    [RequireComponent(typeof(CharacterController))]
    public class CombatActor : MonoBehaviour, IDamageable
    {
        public const float TickTime = 1f / 60f;
        private const float FallLimit = -20f;

        public string DisplayName = "Joueur";
        public bool IsBot;
        public int Team;
        public MovementConfig Movement;
        public PlayerWeapon Weapon;
        // Body seen by the others, with its hitboxes. The body stands on this point.
        public Transform Body;
        // Optional: carries the weapon model of a bot. The player's weapon follows the camera.
        public Transform AimPivot;

        public float MaxHealth = 100f;
        public float RegenerationDelay = 5f;
        public float RegenerationSpeed = 25f;

        private CharacterController controller;
        private UnityMotorWorld world;
        private MotorState current;
        private MotorState previous;
        private float sinceDamage;
        private float yaw;
        private float pitch;

        public event Action<CombatActor> Spawned;
        public event Action<CombatActor, DamageInfo> Damaged;
        public event Action<CombatActor, DamageInfo> Eliminated;

        public MotorState Motor
        {
            get { return current; }
        }

        public float Health { get; private set; }
        public float Armor { get; private set; }
        public PlayerButtons LastButtons { get; private set; }
        public bool Alive { get; private set; }
        // During the countdown, the player can look around but not move or shoot.
        public bool Frozen { get; set; }

        public Vector3 EyePosition
        {
            get { return current.Position + Vector3.up * current.EyeHeight; }
        }

        public Vector3 ChestPosition
        {
            get { return current.Position + Vector3.up * (current.Height * 0.65f); }
        }

        public float SpawnYaw { get; private set; }

        private void Awake()
        {
            Time.fixedDeltaTime = TickTime;
            // Actors walk through each other, so nobody can block a passage.
            Physics.IgnoreLayerCollision(gameObject.layer, gameObject.layer, true);
            controller = GetComponent<CharacterController>();
            world = new UnityMotorWorld(controller);
            Weapon.Owner = this;
        }

        public void Spawn(Vector3 position, float facing)
        {
            current = previous = MotorState.Create(position, Movement.Settings);
            world.Teleport(position);
            SpawnYaw = yaw = facing;
            pitch = 0f;
            Health = MaxHealth;
            Armor = 0f;
            LastButtons = PlayerButtons.None;
            sinceDamage = 0f;
            Alive = true;
            Weapon.Refill();
            SetVisible(true);
            Spawned?.Invoke(this);
        }

        public void Step(PlayerCommand cmd)
        {
            if (!Alive)
            {
                return;
            }

            if (Frozen)
            {
                cmd.Move = Vector2.zero;
                cmd.Buttons = PlayerButtons.None;
            }

            LastButtons = cmd.Buttons;
            yaw = cmd.Yaw;
            pitch = cmd.Pitch;
            previous = current;
            PlayerMotor.Step(ref current, cmd, Movement.Settings, world, TickTime);
            Weapon.Step(cmd, current, TickTime);

            sinceDamage += TickTime;
            if (sinceDamage > RegenerationDelay)
            {
                Health = Mathf.Min(MaxHealth, Health + RegenerationSpeed * TickTime);
            }

            if (current.Position.y < FallLimit)
            {
                Eliminate(new DamageInfo { Amount = Health });
            }
        }

        public bool TakeDamage(in DamageInfo info)
        {
            if (!Alive || Frozen)
            {
                return false;
            }

            float absorbed = Mathf.Min(Armor, info.Amount);
            Armor -= absorbed;
            Health -= info.Amount - absorbed;
            sinceDamage = 0f;
            Damaged?.Invoke(this, info);

            if (Health > 0f)
            {
                return false;
            }

            Eliminate(info);
            return true;
        }

        public void Restore(float health, float armor)
        {
            Health = Mathf.Min(MaxHealth, Health + health);
            Armor += armor;
        }

        /// <summary>The storm ignores plates.</summary>
        public void TakeStormDamage(float amount)
        {
            Health -= amount;
            sinceDamage = 0f;
            if (Health <= 0f)
            {
                Eliminate(new DamageInfo { Amount = amount });
            }
        }

        /// <summary>"Impulsion" gadget: a leap in the direction of the view.</summary>
        public void Boost()
        {
            current.Velocity += PlayerMotor.Forward(yaw) * 9f;
            current.Velocity.y = 9f;
            current.Mode = MotorMode.Air;
        }

        /// <summary>Feet and eye position, smoothed between two simulation ticks.</summary>
        public void GetSmoothed(out Vector3 feet, out float eye)
        {
            float blend = Mathf.Clamp01((Time.time - Time.fixedTime) / TickTime);
            feet = Vector3.Lerp(previous.Position, current.Position, blend);
            eye = Mathf.Lerp(previous.EyeHeight, current.EyeHeight, blend);
        }

        private void Eliminate(in DamageInfo info)
        {
            Health = 0f;
            Alive = false;
            SetVisible(false);
            // Teleport switches it back on at the next spawn.
            controller.enabled = false;
            Eliminated?.Invoke(this, info);
        }

        private void SetVisible(bool visible)
        {
            if (Body != null)
            {
                Body.gameObject.SetActive(visible);
            }

            Weapon.Model.gameObject.SetActive(visible);
        }

        private void LateUpdate()
        {
            if (!Alive || Body == null)
            {
                return;
            }

            GetSmoothed(out Vector3 feet, out float eye);
            Body.SetPositionAndRotation(feet, Quaternion.Euler(0f, yaw, 0f));
            Body.localScale = new Vector3(1f, current.Height / Movement.Settings.StandHeight, 1f);

            if (AimPivot != null)
            {
                AimPivot.SetPositionAndRotation(feet + Vector3.up * eye, Quaternion.Euler(pitch, yaw, 0f));
            }
        }
    }
}
