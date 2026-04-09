import unreal

def renameAssets(searchPattern, replacePattern, useCase):
    systemLib = unreal.SystemLibrary()
    editorUtil = unreal.EditorUtilityLibrary()
    stringLib = unreal.StringLibrary

    #get assets
    selectedAssets = editorUtil.get_selected_assets()
    numAssets = len(selectedAssets)
    replaced = 0

    unreal.log("Selected {} assets".format(numAssets))

    #For loop to go through each asset
    for asset in selectedAssets:
        assetName = systemLib.get_object_name(asset)

        #Check if the asset name contains the name/letter to be replaced
        if stringLib.contains(assetName, searchPattern, use_case = useCase):
            searchCase = unreal.SearchCase.CASE_SENSITIVE if useCase else unreal.SearchCase.IGNORE_CASE
            replacedName = stringLib.replace(assetName, searchPattern, replacePattern, search_case=searchCase)
            editorUtil.rename_asset(asset, replacedName)

            replaced += 1
            unreal.log("Replaced {} with {}".format(assetName, replacedName))
        else:
            unreal.log("{} did not match the search pattern".format(assetName))

    
    unreal.log("Replaced {} of {} assets".format(replaced, numAssets))


renameAssets("New", "Old", True)