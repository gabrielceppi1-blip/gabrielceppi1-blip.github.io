using UnityEngine;

namespace CombatZone
{
    public struct MoveResult
    {
        public bool Below;
        public bool Sides;
        public bool Above;
    }

    /// <summary>
    /// What the motor needs from the world. The game uses Unity physics (UnityMotorWorld);
    /// the automated tests use a small box world.
    /// Positions are always the player's feet.
    /// </summary>
    public interface IMotorWorld
    {
        Vector3 Position { get; }
        void Teleport(Vector3 position);
        void SetHeight(float height);
        MoveResult Move(Vector3 delta);
        bool HasHeadroom(float height);
        bool ProbeGround(out Vector3 normal);
        bool FindLedge(Vector3 forward, float minHeight, float maxHeight, float standHeight, out Vector3 standPoint);
        bool FindZipline(Vector3 point, float radius, out int id, out float distance);
        bool GetZipline(int id, out Vector3 start, out Vector3 end);
    }
}
