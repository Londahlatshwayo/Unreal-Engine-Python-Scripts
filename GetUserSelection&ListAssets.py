import unreal

EditorAssetLibrary = unreal.EditorAssetLibrary()
assets = EditorAssetLibrary.list_assets("/Game")

print(assets)