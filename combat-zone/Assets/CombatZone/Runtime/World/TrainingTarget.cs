using UnityEngine;

namespace CombatZone
{
    /// <summary>Target that falls when knocked out, then stands up again.</summary>
    public class TrainingTarget : MonoBehaviour, IDamageable
    {
        public float MaxHealth = 100f;
        public float ResetDelay = 2f;
        public float Travel;
        public float TravelSpeed = 2f;

        private Vector3 home;
        private float health;
        private float downUntil;
        private bool down;

        public static int Knockouts { get; private set; }

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        private static void ResetStatics()
        {
            Knockouts = 0;
        }

        private void Awake()
        {
            home = transform.position;
            health = MaxHealth;
        }

        public bool TakeDamage(in DamageInfo info)
        {
            if (down)
            {
                return false;
            }

            health -= info.Amount;
            if (health > 0f)
            {
                return false;
            }

            down = true;
            downUntil = Time.time + ResetDelay;
            Knockouts++;
            return true;
        }

        private void Update()
        {
            if (down && Time.time >= downUntil)
            {
                down = false;
                health = MaxHealth;
            }

            Quaternion wanted = Quaternion.Euler(down ? 85f : 0f, 0f, 0f);
            transform.rotation = Quaternion.RotateTowards(transform.rotation, wanted, 500f * Time.deltaTime);

            if (Travel > 0f)
            {
                float offset = Mathf.PingPong(Time.time * TravelSpeed, Travel * 2f) - Travel;
                transform.position = home + Vector3.right * offset;
            }
        }
    }
}
