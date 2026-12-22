using UnityEngine;

namespace CombatZone
{
    /// <summary>
    /// Shows only the map tiles near the camera. Collisions stay everywhere, because the bots
    /// on the other side of the map still need them.
    /// </summary>
    public class MapStreamer : MonoBehaviour
    {
        public const float TileSize = 150f;

        public Camera View;
        public GameObject[] Tiles;
        public Vector3[] Centers;

        private int next;

        private void Update()
        {
            // A few tiles per frame, to avoid a visible hitch.
            for (int i = 0; i < 12; i++)
            {
                next = (next + 1) % Tiles.Length;
                float distance = SignalMap.Flat(Centers[next] - View.transform.position);
                float limit = Mathf.Min(View.farClipPlane, 460f) + TileSize * 0.7f;
                bool visible = distance < (Tiles[next].activeSelf ? limit + 30f : limit);
                if (visible != Tiles[next].activeSelf)
                {
                    Tiles[next].SetActive(visible);
                }
            }
        }
    }
}
