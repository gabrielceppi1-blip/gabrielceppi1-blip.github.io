using UnityEngine;

namespace CombatZone
{
    /// <summary>Training scene: places the player, and puts them back at once after a fall.</summary>
    public class TrainingDirector : MonoBehaviour
    {
        public CombatActor Player;

        private void Start()
        {
            Respawn();
        }

        private void FixedUpdate()
        {
            if (!Player.Alive)
            {
                Respawn();
            }
        }

        public void Respawn()
        {
            Player.Spawn(GreyboxLayout.Spawn, 0f);
        }
    }
}
