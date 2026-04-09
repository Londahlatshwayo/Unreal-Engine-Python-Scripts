import unreal

# unreal classes
editorLevelLib = unreal.EditorLevelLibrary()
editorFilterLib = unreal.EditorFilterLibrary()

#get all actors and filter to type
actors = editorLevelLib.get_all_level_actors()


skeletalMeshes = editorFilterLib.by_class(actors, unreal.SkeletalMeshActor)
staticMeshesNoPrefix = editorFilterLib.by_class(actors, unreal.StaticMeshActor)
decals = editorFilterLib.by_class(actors, unreal.DecalActor)
postProcessVolume = editorFilterLib.by_class(actors, unreal.PostProcessVolume)
directionalLight = editorFilterLib.by_class(actors, unreal.DirectionalLight)
rectLight = editorFilterLib.by_class(actors, unreal.RectLight)
pointLight = editorFilterLib.by_class(actors, unreal.PointLight)
spotLight = editorFilterLib.by_class(actors, unreal.SpotLight)
skyAtmosphere = editorFilterLib.by_class(actors, unreal.SkyAtmosphere)
cameras = editorFilterLib.by_class(actors, unreal.CameraActor)
levelSequenceActor = editorFilterLib.by_class(actors, unreal.LevelSequenceActor)
blueprints = editorFilterLib.by_id_name(actors, "BP_")

moved = 0

#create a mapping between folder names and arrays actors
mapping = {
    
    "SkeletalMeshes": skeletalMeshes,
    "StaticMeshesNoPrefix": staticMeshesNoPrefix,
    "Decals": decals,
    "PostProcessVolume": postProcessVolume,
    "DirectionalLights": directionalLight,
    "RectLights": rectLight,
    "PointsLights": pointLight,
    "SpotLights": spotLight,
    "SkyAtmosphere": skyAtmosphere,
    "Cameras": cameras,
    "LevelSequenceActor": levelSequenceActor,
    "Blueprints": blueprints

}

#iterate through all the actors and put them into mapped folders
for folderName in mapping:
    for actor in mapping[folderName]:
        actorName = actor.get_fname()
        actor.set_folder_path(folderName)
        unreal.log("Moved {} into {}".format(actorName, folderName))

        moved +=1

unreal.log("Moved {} actors into folders".format(moved))