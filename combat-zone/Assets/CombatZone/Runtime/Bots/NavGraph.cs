using System.Collections.Generic;
using UnityEngine;

namespace CombatZone
{
    public enum NavLinkKind
    {
        Walk,
        Climb,
        Zipline
    }

    public struct NavLink
    {
        public int From;
        public int To;
        public NavLinkKind Kind;
        public bool BothWays;

        public NavLink(int from, int to, NavLinkKind kind = NavLinkKind.Walk, bool bothWays = true)
        {
            From = from;
            To = to;
            Kind = kind;
            BothWays = bothWays;
        }
    }

    /// <summary>What a bot needs to find its way.</summary>
    public interface INavMap
    {
        int Count { get; }
        Vector3 Node(int index);
        int Nearest(Vector3 point);
        NavLinkKind KindOf(int from, int to);
        bool FindPath(int start, int goal, List<int> path);
    }

    /// <summary>Walkable points and the links between them, with a shortest-path search.</summary>
    public class NavGraph : INavMap
    {
        private readonly Vector3[] nodes;
        private readonly NavLink[] links;
        private readonly float[] cost;
        private readonly int[] cameFrom;
        private readonly bool[] closed;

        public NavGraph(Vector3[] nodes, NavLink[] links)
        {
            this.nodes = nodes;
            this.links = links;
            cost = new float[nodes.Length];
            cameFrom = new int[nodes.Length];
            closed = new bool[nodes.Length];
        }

        public int Count
        {
            get { return nodes.Length; }
        }

        public Vector3 Node(int index)
        {
            return nodes[index];
        }

        public int Nearest(Vector3 point)
        {
            int best = 0;
            float bestDistance = float.MaxValue;
            for (int i = 0; i < nodes.Length; i++)
            {
                // Height counts more: the node just below a platform is not really close.
                Vector3 d = nodes[i] - point;
                d.y *= 3f;
                if (d.sqrMagnitude < bestDistance)
                {
                    bestDistance = d.sqrMagnitude;
                    best = i;
                }
            }

            return best;
        }

        public NavLinkKind KindOf(int from, int to)
        {
            foreach (NavLink link in links)
            {
                if ((link.From == from && link.To == to) || (link.BothWays && link.From == to && link.To == from))
                {
                    return link.Kind;
                }
            }

            return NavLinkKind.Walk;
        }

        /// <summary>Fills path with node indices, start and goal included.</summary>
        public bool FindPath(int start, int goal, List<int> path)
        {
            path.Clear();
            for (int i = 0; i < nodes.Length; i++)
            {
                cost[i] = float.MaxValue;
                cameFrom[i] = -1;
                closed[i] = false;
            }

            cost[start] = 0f;
            while (true)
            {
                int node = CheapestOpen();
                if (node < 0)
                {
                    return false;
                }

                if (node == goal)
                {
                    break;
                }

                closed[node] = true;
                foreach (NavLink link in links)
                {
                    if (link.From == node)
                    {
                        Relax(node, link.To);
                    }
                    else if (link.BothWays && link.To == node)
                    {
                        Relax(node, link.From);
                    }
                }
            }

            for (int i = goal; i >= 0; i = cameFrom[i])
            {
                path.Add(i);
            }

            path.Reverse();
            return true;
        }

        private int CheapestOpen()
        {
            int best = -1;
            for (int i = 0; i < nodes.Length; i++)
            {
                if (!closed[i] && cost[i] < float.MaxValue && (best < 0 || cost[i] < cost[best]))
                {
                    best = i;
                }
            }

            return best;
        }

        private void Relax(int from, int to)
        {
            float total = cost[from] + (nodes[to] - nodes[from]).magnitude;
            if (total < cost[to])
            {
                cost[to] = total;
                cameFrom[to] = from;
            }
        }
    }
}
