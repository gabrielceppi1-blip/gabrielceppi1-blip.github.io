using UnityEngine;

namespace CombatZone
{
    [CreateAssetMenu(menuName = "Combat Zone/Signal Config")]
    public class SignalConfig : ScriptableObject
    {
        public int MapSeed = 1;
        public float DropChoiceTime = 20f;
        public SignalSettings Settings = new SignalSettings();
    }
}
