using NUnit.Framework;
using UnityEngine;

namespace CombatZone.Tests
{
    public class TouchTests
    {
        private const float Aspect = 2f;

        private static TouchPoint At(int id, float x, float y)
        {
            return new TouchPoint { Id = id, Position = new Vector2(x, y) };
        }

        private static TouchPoint On(TouchControls c, int id, PlayerButtons action)
        {
            foreach (TouchButton b in c.Layout.Buttons)
            {
                if (b.Action == action)
                {
                    return At(id, Aspect - b.FromRight, b.FromTop);
                }
            }

            Assert.Fail("No button for " + action);
            return default;
        }

        [Test]
        public void StickMovesForwardAndSprints()
        {
            TouchControls c = new TouchControls(TouchLayout.Default());
            c.Step(new[] { At(1, 0.3f, 0.7f) }, 1, Aspect);
            c.Step(new[] { At(1, 0.3f, 0.6f) }, 1, Aspect);
            Assert.Greater(c.Move.y, 0.7f);
            Assert.AreEqual(PlayerButtons.None, c.Held);
            c.Step(new[] { At(1, 0.3f, 0.5f) }, 1, Aspect);
            Assert.AreEqual(1f, c.Move.y, 0.001f);
            Assert.AreEqual(PlayerButtons.Sprint, c.Held);
        }

        [Test]
        public void MoveLookAndFireTogether()
        {
            TouchControls c = new TouchControls(TouchLayout.Default());
            TouchPoint fire = On(c, 2, PlayerButtons.Fire);
            c.Step(new[] { At(1, 0.3f, 0.7f), fire }, 2, Aspect);
            fire.Position = new Vector2(fire.Position.x - 0.3f, fire.Position.y);
            c.Step(new[] { At(1, 0.2f, 0.7f), fire }, 2, Aspect);
            Assert.Less(c.Move.x, -0.5f);
            Assert.AreEqual(-0.3f, c.LookDelta.x, 0.001f);
            Assert.AreEqual(PlayerButtons.Fire, c.Held, "Fire stays held when the finger slides off");
            c.Step(new TouchPoint[0], 0, Aspect);
            Assert.AreEqual(PlayerButtons.None, c.Held);
            Assert.AreEqual(0f, c.Move.magnitude);
        }

        [Test]
        public void AimIsAToggle()
        {
            TouchControls c = new TouchControls(TouchLayout.Default());
            TouchPoint aim = On(c, 1, PlayerButtons.Aim);
            c.Step(new[] { aim }, 1, Aspect);
            c.Step(new TouchPoint[0], 0, Aspect);
            Assert.AreEqual(PlayerButtons.Aim, c.Held);
            c.Step(new[] { aim }, 1, Aspect);
            Assert.AreEqual(PlayerButtons.None, c.Held);
        }

        [Test]
        public void MovedButtonStaysOnScreen()
        {
            TouchLayout layout = TouchLayout.Default();
            TouchControls.MoveButton(layout, 0, new Vector2(5f, -3f), Aspect);
            Assert.AreEqual(layout.Buttons[0].Radius, layout.Buttons[0].FromRight, 0.001f);
            Assert.AreEqual(layout.Buttons[0].Radius, layout.Buttons[0].FromTop, 0.001f);
        }

        [TestCase(1.33f)]
        [TestCase(1.78f)]
        [TestCase(2.22f)]
        public void DefaultButtonsDoNotOverlap(float aspect)
        {
            TouchButton[] b = TouchLayout.Default().Buttons;
            for (int i = 0; i < b.Length; i++)
            {
                Assert.LessOrEqual(b[i].FromTop + b[i].Radius, 1f);
                Assert.Greater(aspect - b[i].FromRight - b[i].Radius, aspect * 0.4f, b[i].Label + " is on the stick area");
                for (int j = i + 1; j < b.Length; j++)
                {
                    Vector2 d = new Vector2(b[i].FromRight - b[j].FromRight, b[i].FromTop - b[j].FromTop);
                    Assert.Greater(d.magnitude, b[i].Radius + b[j].Radius, b[i].Label + " / " + b[j].Label);
                }
            }
        }

        [Test]
        public void ResolutionFollowsTheFrameRate()
        {
            AdaptiveScale scale = new AdaptiveScale(0.5f, 1f, 60f);
            for (int i = 0; i < 600; i++) { scale.AddFrame(1f / 35f); }
            Assert.AreEqual(0.5f, scale.Scale, 0.001f);
            for (int i = 0; i < 4000; i++) { scale.AddFrame(1f / 60f); }
            Assert.AreEqual(1f, scale.Scale, 0.001f);
        }
    }
}
