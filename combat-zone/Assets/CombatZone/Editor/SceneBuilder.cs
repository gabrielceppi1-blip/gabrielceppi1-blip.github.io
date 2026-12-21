using System;
using System.Collections.Generic;
using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.SceneManagement;
using Object = UnityEngine.Object;

namespace CombatZone.EditorTools
{
    /// <summary>
    /// "Combat Zone" menu: creates the materials, the tuning assets and the test scenes.
    /// Existing tuning assets are kept.
    /// </summary>
    public static class SceneBuilder
    {
        private const string Root = "Assets/CombatZone";
        private const string TrainingPath = Root + "/Scenes/Etape1_Entrainement.unity";
        private const string MatchPath = Root + "/Scenes/Etape2_Match.unity";
        private const int IgnoreRaycastLayer = 2;

        private static readonly string[] AllyNames = { "Dune", "Silex", "Mistral", "Quartz" };
        private static readonly string[] RivalNames = { "Ocre", "Cobalt", "Vertige", "Ferraille", "Zénith" };

        private static Material[] materials;
        private static Material neon;
        private static Material spark;

        [MenuItem("Combat Zone/Construire la scène de l'étape 1 (entraînement)")]
        public static void BuildTraining()
        {
            if (!Begin(TrainingPath, out Scene scene))
            {
                return;
            }

            BuildMap(GreyboxLayout.Boxes);
            BuildTargets();
            ShotEffects effects = BuildEffects();
            PlayerController player = BuildPlayer(effects, GreyboxLayout.Spawn, 0f);
            TrainingDirector training = new GameObject("Entrainement").AddComponent<TrainingDirector>();
            training.Player = player.GetComponent<CombatActor>();
            player.Training = training;
            BuildHud(player, null);
            Finish(scene, TrainingPath);
        }

        [MenuItem("Combat Zone/Construire la scène de l'étape 2 (match 3 contre 3)")]
        public static void BuildMatch3()
        {
            BuildMatch(3);
        }

        [MenuItem("Combat Zone/Construire la scène de l'étape 2 (match 5 contre 5)")]
        public static void BuildMatch5()
        {
            BuildMatch(5);
        }

        private static void BuildMatch(int teamSize)
        {
            if (!Begin(MatchPath, out Scene scene))
            {
                return;
            }

            BuildMap(GreyboxLayout.Boxes);
            BuildMap(GreyboxLayout.MatchBoxes);
            ShotEffects effects = BuildEffects();

            // Three difficulties are created; choose one per bot in its BotController.
            GetData<BotConfig>("Bot_Facile", c => c.Settings = BotSettings.Easy());
            GetData<BotConfig>("Bot_Difficile", c => c.Settings = BotSettings.Hard());
            BotConfig normal = GetData<BotConfig>("Bot_Normal");

            MatchDirector match = new GameObject("Match").AddComponent<MatchDirector>();
            match.Config = GetData<MatchConfig>("Match");
            List<CombatActor> actors = new List<CombatActor>();

            PlayerController player = BuildPlayer(effects, GreyboxLayout.TeamSpawns(0)[0], 0f);
            actors.Add(player.GetComponent<CombatActor>());
            for (int i = 1; i < teamSize; i++)
            {
                actors.Add(BuildBot(AllyNames[i - 1], 0, i, effects, normal, match));
            }

            for (int i = 0; i < teamSize; i++)
            {
                actors.Add(BuildBot(RivalNames[i], 1, i, effects, normal, match));
            }

            match.Actors = actors.ToArray();
            BuildHud(player, match);
            Finish(scene, MatchPath);
        }

        private static bool Begin(string path, out Scene scene)
        {
            scene = default;
            if (EditorApplication.isPlaying)
            {
                EditorUtility.DisplayDialog("Combat Zone", "Quitte d'abord le mode Play.", "OK");
                return false;
            }

            if (File.Exists(path) && !EditorUtility.DisplayDialog("Combat Zone",
                    "La scène existe déjà. La reconstruire efface les changements faits dedans.", "Reconstruire", "Annuler"))
            {
                return false;
            }

            if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
            {
                return false;
            }

            Directory.CreateDirectory(Root + "/Scenes");
            Directory.CreateDirectory(Root + "/Materials");
            Directory.CreateDirectory(Root + "/Data");
            AssetDatabase.Refresh();

            scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
            materials = new[]
            {
                GetMaterial("Sable", new Color(0.78f, 0.45f, 0.25f), false),
                GetMaterial("Beton", new Color(0.55f, 0.47f, 0.42f), false),
                GetMaterial("Sombre", new Color(0.13f, 0.12f, 0.15f), false),
                GetMaterial("Orange", new Color(0.85f, 0.32f, 0.08f), false),
                GetMaterial("Turquoise", new Color(0.05f, 0.6f, 0.55f), false)
            };
            neon = GetMaterial("NeonTurquoise", new Color(0.1f, 1f, 0.9f), true);
            spark = GetMaterial("NeonOrange", new Color(1f, 0.45f, 0.12f), true);

            BuildLight();
            BuildZipline();
            return true;
        }

        private static void Finish(Scene scene, string path)
        {
            EditorSceneManager.SaveScene(scene, path);

            List<EditorBuildSettingsScene> scenes = new List<EditorBuildSettingsScene>();
            foreach (string known in new[] { MatchPath, TrainingPath })
            {
                if (File.Exists(known))
                {
                    scenes.Add(new EditorBuildSettingsScene(known, true));
                }
            }

            // Hidden objects behind walls are then skipped while playing.
            StaticOcclusionCulling.Compute();
            EditorSceneManager.SaveScene(scene, path);

            EditorBuildSettings.scenes = scenes.ToArray();
            AssetDatabase.SaveAssets();
            Debug.Log("Combat Zone : scène prête. Appuie sur Play.");
        }

        private static Material Paint(GreyboxColor color)
        {
            return materials[(int)color];
        }

        private static void BuildLight()
        {
            GameObject sun = new GameObject("Soleil");
            sun.transform.rotation = Quaternion.Euler(28f, -35f, 0f);
            Light light = sun.AddComponent<Light>();
            light.type = LightType.Directional;
            light.color = new Color(1f, 0.78f, 0.55f);
            light.intensity = 1.6f;
            light.shadows = LightShadows.Soft;

            RenderSettings.sun = light;
            RenderSettings.ambientMode = AmbientMode.Flat;
            RenderSettings.ambientLight = new Color(0.32f, 0.36f, 0.42f);
            RenderSettings.fog = true;
            RenderSettings.fogMode = FogMode.Linear;
            RenderSettings.fogColor = new Color(0.8f, 0.5f, 0.32f);
            RenderSettings.fogStartDistance = 30f;
            RenderSettings.fogEndDistance = 140f;
        }

        private static void BuildMap(GreyboxBox[] boxes)
        {
            Transform parent = new GameObject("Map").transform;
            foreach (GreyboxBox box in boxes)
            {
                GameObject go = Cube(box.Name, parent, box.Center, box.Size, Paint(box.Color));
                go.transform.rotation = Quaternion.Euler(box.SlopeX, 0f, 0f);
                go.isStatic = true;
            }
        }

        private static void BuildZipline()
        {
            Material post = Paint(GreyboxColor.Dark);
            GameObject go = new GameObject("Tyrolienne");
            Zipline zipline = go.AddComponent<Zipline>();
            zipline.Id = 1;
            zipline.StartPoint = Point("Depart", go.transform, GreyboxLayout.ZiplineStart);
            zipline.EndPoint = Point("Arrivee", go.transform, GreyboxLayout.ZiplineEnd);

            LineRenderer line = go.AddComponent<LineRenderer>();
            line.sharedMaterial = neon;
            line.positionCount = 2;
            line.SetPosition(0, GreyboxLayout.ZiplineStart);
            line.SetPosition(1, GreyboxLayout.ZiplineEnd);
            line.startWidth = line.endWidth = 0.06f;

            Vector3 along = (GreyboxLayout.ZiplineEnd - GreyboxLayout.ZiplineStart).normalized;
            BuildPost(go.transform, GreyboxLayout.ZiplineStart - along * 0.5f, 6f, post);
            BuildPost(go.transform, GreyboxLayout.ZiplineEnd + along * 0.5f, 2.5f, post);
        }

        private static void BuildPost(Transform parent, Vector3 top, float floor, Material material)
        {
            Vector3 center = new Vector3(top.x, (top.y + floor) * 0.5f, top.z);
            GameObject go = Cube("Poteau", parent, center, new Vector3(0.15f, top.y - floor, 0.15f), material);
            // Decorative: it must not stop a player who arrives at full speed.
            Object.DestroyImmediate(go.GetComponent<Collider>());
        }

        private static void BuildTargets()
        {
            Transform parent = new GameObject("Cibles").transform;
            foreach (TargetSpot spot in GreyboxLayout.Targets)
            {
                GameObject go = new GameObject("Cible");
                go.transform.SetParent(parent);
                go.transform.position = spot.Position;
                go.AddComponent<Rigidbody>().isKinematic = true;
                go.AddComponent<TrainingTarget>().Travel = spot.Travel;

                Cube("Corps", go.transform, spot.Position + Vector3.up * 0.75f, new Vector3(0.6f, 1.5f, 0.3f), Paint(GreyboxColor.Turquoise));
                GameObject top = Cube("Tete", go.transform, spot.Position + Vector3.up * 1.68f, new Vector3(0.3f, 0.32f, 0.28f), spark);
                top.AddComponent<Hitbox>();
            }
        }

        private static ShotEffects BuildEffects()
        {
            ShotEffects effects = new GameObject("Effets").AddComponent<ShotEffects>();
            effects.TracerMaterial = neon;
            effects.ImpactMaterial = spark;
            return effects;
        }

        private static void BuildHud(PlayerController player, MatchDirector match)
        {
            GraphicsLevels graphics = new GameObject("Graphismes").AddComponent<GraphicsLevels>();
            graphics.View = player.View;
            TouchScreen touch = new GameObject("Ecran tactile").AddComponent<TouchScreen>();
            touch.Player = player;
            touch.Graphics = graphics;
            player.Touch = touch;

            DebugHud hud = new GameObject("Affichage de test").AddComponent<DebugHud>();
            hud.Player = player;
            hud.Match = match;
        }

        private static PlayerController BuildPlayer(ShotEffects effects, Vector3 position, float yaw)
        {
            GameObject view = new GameObject("Camera");
            view.tag = "MainCamera";
            view.transform.SetPositionAndRotation(position + Vector3.up * 1.65f, Quaternion.Euler(0f, yaw, 0f));
            Camera camera = view.AddComponent<Camera>();
            camera.nearClipPlane = 0.05f;
            camera.farClipPlane = 300f;
            camera.clearFlags = CameraClearFlags.SolidColor;
            camera.backgroundColor = RenderSettings.fogColor;
            view.AddComponent<AudioListener>();

            CombatActor actor = BuildActor("Joueur", position, effects, view.transform);
            // Bots shoot at these hitboxes; the player does not see their own body.
            BuildBody(actor, null);

            PlayerController controller = actor.gameObject.AddComponent<PlayerController>();
            controller.View = camera;
            return controller;
        }

        private static CombatActor BuildBot(string name, int team, int index, ShotEffects effects, BotConfig config, MatchDirector match)
        {
            Transform pivot = new GameObject("Visee " + name).transform;
            CombatActor actor = BuildActor(name, GreyboxLayout.TeamSpawns(team)[index], effects, pivot);
            pivot.SetParent(actor.transform);
            actor.IsBot = true;
            actor.Team = team;
            actor.AimPivot = pivot;
            actor.Weapon.IsLocal = false;
            BuildBody(actor, team == 0 ? Paint(GreyboxColor.Turquoise) : Paint(GreyboxColor.Orange));

            BotController bot = actor.gameObject.AddComponent<BotController>();
            bot.Config = config;
            bot.Match = match;
            bot.Seed = team * 10 + index;
            return actor;
        }

        private static CombatActor BuildActor(string name, Vector3 position, ShotEffects effects, Transform weaponParent)
        {
            GameObject go = new GameObject(name);
            go.layer = IgnoreRaycastLayer;
            go.transform.position = position;

            CharacterController body = go.AddComponent<CharacterController>();
            body.height = 1.8f;
            body.radius = 0.35f;
            body.center = new Vector3(0f, 0.9f, 0f);
            body.stepOffset = 0.35f;
            body.slopeLimit = 50f;
            body.skinWidth = 0.035f;
            body.minMoveDistance = 0f;

            PlayerWeapon weapon = go.AddComponent<PlayerWeapon>();
            weapon.Data = GetData<WeaponData>("Arme_Braise71");
            weapon.Effects = effects;
            BuildGun(weapon, weaponParent);

            CombatActor actor = go.AddComponent<CombatActor>();
            actor.DisplayName = name;
            actor.Movement = GetData<MovementConfig>("Deplacements");
            actor.Weapon = weapon;
            return actor;
        }

        /// <summary>Hitboxes, on the default layer so that shots find them. Without a material, they are invisible.</summary>
        private static void BuildBody(CombatActor actor, Material material)
        {
            Transform body = new GameObject("Corps").transform;
            body.SetParent(actor.transform, false);
            actor.Body = body;

            BodyPart("Buste", body, new Vector3(0f, 1.08f, 0f), new Vector3(0.5f, 0.72f, 0.3f), material);
            BodyPart("Jambes", body, new Vector3(0f, 0.36f, 0f), new Vector3(0.4f, 0.72f, 0.26f), material == null ? null : Paint(GreyboxColor.Dark));
            GameObject head = BodyPart("Tete", body, new Vector3(0f, 1.62f, 0f), new Vector3(0.28f, 0.32f, 0.3f), material == null ? null : Paint(GreyboxColor.Dark));
            head.AddComponent<Hitbox>();

            if (material != null)
            {
                GameObject visor = BodyPart("Visiere", body, new Vector3(0f, 1.65f, 0.15f), new Vector3(0.22f, 0.07f, 0.03f), actor.Team == 0 ? neon : spark);
                Object.DestroyImmediate(visor.GetComponent<Collider>());
            }
        }

        private static GameObject BodyPart(string name, Transform body, Vector3 localPosition, Vector3 size, Material material)
        {
            GameObject go = Cube(name, body, Vector3.zero, size, material);
            go.transform.localPosition = localPosition;
            // A trigger does not stop anyone; only shots look for triggers.
            go.GetComponent<Collider>().isTrigger = true;
            if (material == null)
            {
                Object.DestroyImmediate(go.GetComponent<Renderer>());
            }

            return go;
        }

        private static void BuildGun(PlayerWeapon weapon, Transform parent)
        {
            Material gun = Paint(GreyboxColor.Dark);
            Transform model = new GameObject("Braise 71").transform;
            model.SetParent(parent, false);
            GunPart("Corps", model, new Vector3(0f, 0f, 0f), new Vector3(0.06f, 0.09f, 0.42f), gun);
            GunPart("Canon", model, new Vector3(0f, 0.015f, 0.33f), new Vector3(0.03f, 0.03f, 0.26f), gun);
            GunPart("Poignee", model, new Vector3(0f, -0.1f, -0.1f), new Vector3(0.045f, 0.13f, 0.06f), gun);
            GunPart("Chargeur", model, new Vector3(0f, -0.11f, 0.07f), new Vector3(0.04f, 0.15f, 0.08f), spark);
            GunPart("Cran gauche", model, new Vector3(-0.022f, 0.07f, -0.12f), new Vector3(0.01f, 0.05f, 0.02f), gun);
            GunPart("Cran droit", model, new Vector3(0.022f, 0.07f, -0.12f), new Vector3(0.01f, 0.05f, 0.02f), gun);
            GunPart("Guidon", model, new Vector3(0f, 0.08f, 0.4f), new Vector3(0.006f, 0.1f, 0.01f), spark);

            Transform muzzle = new GameObject("Bouche").transform;
            muzzle.SetParent(model, false);
            muzzle.localPosition = new Vector3(0f, 0.015f, 0.48f);
            weapon.Model = model;
            weapon.Muzzle = muzzle;
        }

        private static GameObject Cube(string name, Transform parent, Vector3 position, Vector3 size, Material material)
        {
            GameObject go = GameObject.CreatePrimitive(PrimitiveType.Cube);
            go.name = name;
            go.transform.SetParent(parent);
            go.transform.position = position;
            go.transform.localScale = size;
            go.GetComponent<Renderer>().sharedMaterial = material;
            return go;
        }

        private static void GunPart(string name, Transform model, Vector3 localPosition, Vector3 size, Material material)
        {
            GameObject go = Cube(name, model, Vector3.zero, size, material);
            Object.DestroyImmediate(go.GetComponent<Collider>());
            go.transform.localPosition = localPosition;
            go.transform.localRotation = Quaternion.identity;
            go.GetComponent<Renderer>().shadowCastingMode = ShadowCastingMode.Off;
        }

        private static Transform Point(string name, Transform parent, Vector3 position)
        {
            Transform point = new GameObject(name).transform;
            point.SetParent(parent);
            point.position = position;
            return point;
        }

        private static T GetData<T>(string name, Action<T> setup = null) where T : ScriptableObject
        {
            string path = Root + "/Data/" + name + ".asset";
            T asset = AssetDatabase.LoadAssetAtPath<T>(path);
            if (asset == null)
            {
                asset = ScriptableObject.CreateInstance<T>();
                setup?.Invoke(asset);
                AssetDatabase.CreateAsset(asset, path);
            }

            return asset;
        }

        private static Material GetMaterial(string name, Color color, bool glowing)
        {
            string path = Root + "/Materials/" + name + ".mat";
            Material material = AssetDatabase.LoadAssetAtPath<Material>(path);
            if (material != null)
            {
                return material;
            }

            Shader shader = Shader.Find(glowing ? "Universal Render Pipeline/Unlit" : "Universal Render Pipeline/Lit");
            if (shader == null)
            {
                Debug.LogError("Combat Zone : URP est absent. Crée le projet avec le modèle Universal 3D.");
                shader = Shader.Find("Standard");
            }

            material = new Material(shader) { color = color };
            if (!glowing)
            {
                material.SetFloat("_Smoothness", 0.1f);
            }

            AssetDatabase.CreateAsset(material, path);
            return material;
        }
    }
}
