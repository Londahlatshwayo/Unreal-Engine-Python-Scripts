from pathlib import Path
import unreal


DestinationPath = "/Game/PythonScriptExperiments"
SourcePath = r"D:/PersonalWorks/Thanos/Textures"
AssetsToImport = list(Path(SourcePath).glob("*.png"))
AssetsToImport = list(map(lambda path: str(path), AssetsToImport))

AssetsImportData = unreal.AutomatedAssetImportData()
AssetsImportData.destination_path = DestinationPath
AssetsImportData.filenames = AssetsToImport
AssetsImportData.replace_existing = True

Imported = set(unreal.AssetToolsHelpers.get_asset_tools().import_assets_automated(AssetsImportData))