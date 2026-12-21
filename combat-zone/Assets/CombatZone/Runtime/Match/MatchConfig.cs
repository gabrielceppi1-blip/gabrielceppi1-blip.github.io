using UnityEngine;

namespace CombatZone
{
    [CreateAssetMenu(menuName = "Combat Zone/Match Config")]
    public class MatchConfig : ScriptableObject
    {
        public MatchSettings Settings = new MatchSettings();
    }
}
