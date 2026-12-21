using UnityEngine;

namespace CombatZone
{
    [CreateAssetMenu(menuName = "Combat Zone/Bot Config")]
    public class BotConfig : ScriptableObject
    {
        public BotSettings Settings = new BotSettings();
    }
}
