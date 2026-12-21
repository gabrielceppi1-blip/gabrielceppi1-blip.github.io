using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.SceneManagement;

namespace CombatZone.EditorTools
{
    /// <summary>
    /// Menu "Combat Zone > Construire la scène de l'étape 1": creates the materials, the tuning
    /// assets and the whole test scene. Existing tuning assets are kept.
    /// </summary>
    public static class Step1SceneBuilder
    {
        private const string Root = "Assets/CombatZone";
        private const string ScenePath = Root + "/Scenes/Etape1_CourDesCiternes.unity";
        private const int IgnoreRaycastLayer = 2;

        [MenuItem("Combat Zone/Construire la scène de l'étape 1")]
        public static void Build()
        {
            if (EditorApplication.isPlaying)
            {
                EditorUtility.DisplayDialog("Combat Zone", "Quitte d'abord le mode Play.", "OK");
                return;
            }

            if (File.Exists(ScenePath) && !EditorUtility.DisplayDialog("Combat Zone",
                    "La scène existe déjà. La reconstruire efface les changements faits dedans.", "Reconstruire", "Annuler"))
            {
                return;
            }

            if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
            {
                return;
            }

            Directory.CreateDirectory(Root + "/Scenes");
            Directory.CreateDirectory(Root + "/Materials");
            Directory.CreateDirectory(Root + "/Data");
            AssetDatabase.Refresh();

            Scene scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);

            Material[] materials =
            {
                GetMaterial("Sable", new Color(0.78f, 0.45f, 0.25f), false),
                GetMaterial("Beton", new Color(0.55f, 0.47f, 0.42f), false),
                GetMaterial("Sombre", new Color(0.13f, 0.12f, 0.15f), false),
                GetMaterial("Orange", new Color(0.85f, 0.32f, 0.08f), false),
                GetMaterial("Turquoise", new Color(0.05f, 0.6f, 0.55f), false)
            };
            Material neon = GetMaterial("NeonTurquoise", new Color(0.1f, 1f, 0.9f), true);
            Material spark = GetMaterial("NeonOrange", new Color(1f, 0.45f, 0.12f), true);

            BuildLight();
            BuildMap(materials);
            BuildZipline(materials[(int)GreyboxColor.Dark], neon);
            BuildTargets(materials[(int)GreyboxColor.Turquoise], spark);
            BuildPlayer(materials[(int)GreyboxColor.Dark], spark, neon);

            EditorSceneManager.SaveScene(scene, ScenePath);
            EditorBuildSettings.scenes = new[] { new EditorBuildSettingsScene(ScenePath, true) };
            AssetDatabase.SaveAssets();
            Debug.Log("Combat Zone : scène prête. Appuie sur Play.");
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

        private static void BuildMap(Material[] materials)
        {
            Transform parent = new GameObject("Map").transform;
            foreach (GreyboxBox box in GreyboxLayout.Boxes)
            {
                GameObject go = Cube(box.Name, parent, box.Center, box.Size, materials[(int)box.Color]);
                go.transform.rotation = Quaternion.Euler(box.SlopeX, 0f, 0f);
                go.isStatic = true;
            }
        }

        private static void BuildZipline(Material post, Material cable)
        {
            GameObject go = new GameObject("Tyrolienne");
            Zipline zipline = go.AddComponent<Zipline>();
            zipline.Id = 1;
            zipline.StartPoint = Point("Depart", go.transform, GreyboxLayout.ZiplineStart);
            zipline.EndPoint = Point("Arrivee", go.transform, GreyboxLayout.ZiplineEnd);

            LineRenderer line = go.AddComponent<LineRenderer>();
            line.sharedMaterial = cable;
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

        private static void BuildTargets(Material body, Material head)
        {
            Transform parent = new GameObject("Cibles").transform;
            foreach (TargetSpot spot in GreyboxLayout.Targets)
            {
                GameObject go = new GameObject("Cible");
                go.transform.SetParent(parent);
                go.transform.position = spot.Position;
                go.AddComponent<Rigidbody>().isKinematic = true;
                go.AddComponent<TrainingTarget>().Travel = spot.Travel;

                Cube("Corps", go.transform, spot.Position + Vector3.up * 0.75f, new Vector3(0.6f, 1.5f, 0.3f), body);
                GameObject top = Cube("Tete", go.transform, spot.Position + Vector3.up * 1.68f, new Vector3(0.3f, 0.32f, 0.28f), head);
                top.AddComponent<Hitbox>();
            }
        }

        private static void BuildPlayer(Material gun, Material accent, Material tracer)
        {
            GameObject player = new GameObject("Joueur");
            player.layer = IgnoreRaycastLayer;
            player.transform.position = GreyboxLayout.Spawn;

            CharacterController body = player.AddComponent<CharacterController>();
            body.height = 1.8f;
            body.radius = 0.35f;
            body.center = new Vector3(0f, 0.9f, 0f);
            body.stepOffset = 0.35f;
            body.slopeLimit = 50f;
            body.skinWidth = 0.035f;
            body.minMoveDistance = 0f;

            GameObject view = new GameObject("Camera");
            view.tag = "MainCamera";
            view.transform.position = GreyboxLayout.Spawn + Vector3.up * 1.65f;
            Camera camera = view.AddComponent<Camera>();
            camera.nearClipPlane = 0.05f;
            camera.farClipPlane = 300f;
            camera.clearFlags = CameraClearFlags.SolidColor;
            camera.backgroundColor = RenderSettings.fogColor;
            view.AddComponent<AudioListener>();

            Transform model = new GameObject("Braise 71").transform;
            model.SetParent(view.transform, false);
            GunPart("Corps", model, new Vector3(0f, 0f, 0f), new Vector3(0.06f, 0.09f, 0.42f), gun);
            GunPart("Canon", model, new Vector3(0f, 0.015f, 0.33f), new Vector3(0.03f, 0.03f, 0.26f), gun);
            GunPart("Poignee", model, new Vector3(0f, -0.1f, -0.1f), new Vector3(0.045f, 0.13f, 0.06f), gun);
            GunPart("Chargeur", model, new Vector3(0f, -0.11f, 0.07f), new Vector3(0.04f, 0.15f, 0.08f), accent);
            GunPart("Cran gauche", model, new Vector3(-0.022f, 0.07f, -0.12f), new Vector3(0.01f, 0.05f, 0.02f), gun);
            GunPart("Cran droit", model, new Vector3(0.022f, 0.07f, -0.12f), new Vector3(0.01f, 0.05f, 0.02f), gun);
            GunPart("Guidon", model, new Vector3(0f, 0.08f, 0.4f), new Vector3(0.006f, 0.1f, 0.01f), accent);
            Transform muzzle = new GameObject("Bouche").transform;
            muzzle.SetParent(model, false);
            muzzle.localPosition = new Vector3(0f, 0.015f, 0.48f);

            ShotEffects effects = new GameObject("Effets").AddComponent<ShotEffects>();
            effects.TracerMaterial = tracer;
            effects.ImpactMaterial = accent;

            PlayerWeapon weapon = player.AddComponent<PlayerWeapon>();
            weapon.Data = GetData<WeaponData>("Arme_Braise71");
            weapon.Effects = effects;
            weapon.Model = model;
            weapon.Muzzle = muzzle;

            PlayerController controller = player.AddComponent<PlayerController>();
            controller.Movement = GetData<MovementConfig>("Deplacements");
            controller.Weapon = weapon;
            controller.View = camera;

            DebugHud hud = new GameObject("Affichage de test").AddComponent<DebugHud>();
            hud.Player = controller;
            hud.Weapon = weapon;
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

        private static T GetData<T>(string name) where T : ScriptableObject
        {
            string path = Root + "/Data/" + name + ".asset";
            T asset = AssetDatabase.LoadAssetAtPath<T>(path);
            if (asset == null)
            {
                asset = ScriptableObject.CreateInstance<T>();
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
