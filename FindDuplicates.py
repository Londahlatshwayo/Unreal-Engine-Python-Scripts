import unreal

EditorActorSubSystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

Actors = EditorActorSubSystem.get_all_level_actors()


#Grouping actors according to their name and class
ActorsPerAssetGroups = []
for Actor in Actors:
    if not isinstance(Actor, unreal.StaticMeshActor):
        continue

    Found = False
    for Group in ActorsPerAssetGroups:
        if Actor.static_mesh_component.static_mesh. get_full_name() == \
                Group[0].static_mesh_component.static_mesh.get_full_name():
            Group.append(Actor)
            Found = True
            break
    if not Found:
        ActorsPerAssetGroups.append([Actor])

#Clean minor asset arrays
ActorsPerAssetGroups = [a for a in ActorsPerAssetGroups if len(a) >=2] 


# Find duplicate actors in the level
DuplicateGroups = []
for ActorsGroup in ActorsPerAssetGroups:
    MatchedIndexes = []

    for i in range(len(ActorsGroup) -1, -1, -1):
        if i in MatchedIndexes:
            continue

        Current = ActorsGroup[i]
        NearbyActors = [Current]
        ActorsGroup.pop(i)

        for j in range(len(ActorsGroup) -1, -1, -1):
            if j in MatchedIndexes:
                continue
            ComparingTo = ActorsGroup[j]
            if Current.get_actor_transform().is_near_equal(ComparingTo.get_actor_transform()):
                NearbyActors.append(ComparingTo)
                MatchedIndexes.append(j)

        if len(NearbyActors) > 1:
            DuplicateGroups.append(NearbyActors)


#Print result
for ActorsGroup in DuplicateGroups:
    for Actor in ActorsGroup:
        print(f"{Actor.get_full_name()} | {Actor.static_mesh_component.static_mesh.get_full_name()} | "
              f"{Actor.get_actor_transform().translation}")
        
print(20* "-")