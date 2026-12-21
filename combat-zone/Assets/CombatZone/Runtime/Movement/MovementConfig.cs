using UnityEngine;

namespace CombatZone
{
    [CreateAssetMenu(menuName = "Combat Zone/Movement Config")]
    public class MovementConfig : ScriptableObject
    {
        public MovementSettings Settings = new MovementSettings();
    }
}
