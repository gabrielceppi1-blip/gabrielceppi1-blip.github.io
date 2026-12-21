using UnityEngine;

namespace CombatZone
{
    /// <summary>Connects the motor to Unity physics through a CharacterController.</summary>
    public class UnityMotorWorld : IMotorWorld
    {
        private const int Mask = Physics.DefaultRaycastLayers;
        private const float Skin = 0.03f;

        private readonly CharacterController controller;
        private readonly Transform transform;

        public UnityMotorWorld(CharacterController controller)
        {
            this.controller = controller;
            transform = controller.transform;
        }

        public Vector3 Position
        {
            get { return transform.position; }
        }

        public void Teleport(Vector3 position)
        {
            // A CharacterController ignores direct position changes while it is enabled.
            controller.enabled = false;
            transform.position = position;
            controller.enabled = true;
        }

        public void SetHeight(float height)
        {
            if (Mathf.Approximately(controller.height, height))
            {
                return;
            }

            controller.height = height;
            controller.center = new Vector3(0f, height * 0.5f, 0f);
        }

        public MoveResult Move(Vector3 delta)
        {
            CollisionFlags flags = controller.Move(delta);
            return new MoveResult
            {
                Below = (flags & CollisionFlags.Below) != 0,
                Sides = (flags & CollisionFlags.Sides) != 0,
                Above = (flags & CollisionFlags.Above) != 0
            };
        }

        public bool HasHeadroom(float height)
        {
            float radius = controller.radius - Skin;
            Vector3 origin = Position + Vector3.up * controller.radius;
            float distance = height - controller.radius - radius;
            return !Physics.SphereCast(origin, radius, Vector3.up, out _, distance, Mask, QueryTriggerInteraction.Ignore);
        }

        public bool ProbeGround(out Vector3 normal)
        {
            // A ray gives the true slope; a sphere would report rounded normals on box edges.
            Vector3 origin = Position + Vector3.up * 0.2f;
            if (Physics.Raycast(origin, Vector3.down, out RaycastHit hit, 0.7f, Mask, QueryTriggerInteraction.Ignore))
            {
                normal = hit.normal;
                return true;
            }

            normal = Vector3.up;
            return false;
        }

        public bool FindLedge(Vector3 forward, float minHeight, float maxHeight, float standHeight, out Vector3 standPoint)
        {
            standPoint = Vector3.zero;
            Vector3 feet = Position;
            float radius = controller.radius;

            // 1. A wall in front, low enough to catch short obstacles.
            Vector3 low = feet + Vector3.up * (minHeight * 0.9f);
            if (!Physics.Raycast(low, forward, out RaycastHit wall, radius + 0.45f, Mask, QueryTriggerInteraction.Ignore)
                || wall.normal.y > 0.3f)
            {
                return false;
            }

            // 2. Its top, looked for from above and slightly behind the wall face.
            Vector3 above = wall.point - wall.normal * (radius + 0.05f);
            above.y = feet.y + maxHeight + 0.1f;
            if (!Physics.Raycast(above, Vector3.down, out RaycastHit top, maxHeight + 0.1f - minHeight, Mask, QueryTriggerInteraction.Ignore)
                || top.normal.y < 0.7f)
            {
                return false;
            }

            // 3. Enough room to climb and to stand on top.
            standPoint = top.point + Vector3.up * Skin;
            float checkRadius = radius - Skin;
            Vector3 bottom = standPoint + Vector3.up * radius;
            Vector3 head = standPoint + Vector3.up * (standHeight - radius);
            if (Physics.CheckCapsule(bottom, head, checkRadius, Mask, QueryTriggerInteraction.Ignore))
            {
                return false;
            }

            float rise = standPoint.y - feet.y;
            return !Physics.SphereCast(feet + Vector3.up * radius, checkRadius, Vector3.up, out _,
                rise + standHeight - radius * 2f, Mask, QueryTriggerInteraction.Ignore);
        }

        public bool FindZipline(Vector3 point, float radius, out int id, out float distance)
        {
            return Zipline.FindNearest(point, radius, out id, out distance);
        }

        public bool GetZipline(int id, out Vector3 start, out Vector3 end)
        {
            return Zipline.TryGet(id, out start, out end);
        }
    }
}
