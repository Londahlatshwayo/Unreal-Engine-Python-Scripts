from pathlib import Path
import unreal

def BatchImportTextures(DestinationPath: str, SourcePath: str) -> set[unreal.Object]:
    AssetsToImport = list(Path(SourcePath).glob("*.png"))
    AssetsToImport = list(map(lambda path: str(path), AssetsToImport))

    AssetsImportData = unreal.AutomatedAssetImportData()
    AssetsImportData.destination_path = DestinationPath
    AssetsImportData.filenames = AssetsToImport
    AssetsImportData.replace_existing = True

    Imported = set(unreal.AssetToolsHelpers.get_asset_tools().import_assets_automated(AssetsImportData))
    return Imported

if __name__ == "__main__":
    Imported = BatchImportTextures("/Game/PythonScriptExperiments", r"D:/PersonalWorks/Thanos/Textures")
    print(Imported)