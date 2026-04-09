import unreal
import os

#instances of unreal classes
editorUtil = unreal.EditorUtilityLibrary()
systemLib = unreal.SystemLibrary()
editorAssetLib = unreal.EditorAssetLibrary()

#get the selected assets
selectedAssets = editorUtil.get_selected_assets()
numAssets = len(selectedAssets)
cleaned = 0

#hard coded parent path
parentDir = "\\Game"

for asset in selectedAssets:
    assetName = systemLib.get_object_name(asset)
    assetClass = asset.get_class()
    className = systemLib.get_class_display_name(assetClass)

    #create path structure and move asset/s
    try:
        newPath = os.path.join(parentDir, className, assetName)
        editorAssetLib.rename_loaded_asset(asset, newPath)
        cleaned += 1
        unreal.log("Cleaned {}")

        unreal.log("Asset {} with class {}".format(assetName, className))   

    except Exception as err:
        unreal.log("Could not move {} to new location {}".format(assetName, newPath))

unreal.log("Cleaned up {} of {} assets".format(cleaned, numAssets))