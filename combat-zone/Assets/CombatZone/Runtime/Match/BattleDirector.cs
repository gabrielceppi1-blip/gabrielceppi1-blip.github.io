using UnityEngine;

namespace CombatZone
{
    /// <summary>What a bot needs from the current game mode.</summary>
    public abstract class BattleDirector : MonoBehaviour
    {
        public CombatActor[] Actors;

        public abstract INavMap CreateNavMap();

        /// <summary>Called about once per second. By default a bot patrols on its own.</summary>
        public virtual void Guide(CombatActor actor, BotBrain brain)
        {
        }

        public virtual PlayerButtons ExtraButtons(CombatActor actor, bool inFight)
        {
            return PlayerButtons.None;
        }
    }
}
