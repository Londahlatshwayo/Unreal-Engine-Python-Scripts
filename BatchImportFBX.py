from pathlib import Path
from typing import List
import unreal



DestinationPath = "/Game/PythonScriptExperiments"
SourcePath = r"D:/PersonalWorks/Thanos/Models/Low"
AssetsToImport = list(Path(SourcePath).glob("*.fbx"))

StaticMeshImportData = unreal.FbxStaticMeshImportData()
StaticMeshImportData.combine_meshes = True
StaticMeshImportData.remove_degenerates = True
#StaticMeshImportData.static_mesh_lod_group = 

Options = unreal.FbxImportUI()
Options.import_mesh = True
Options.import_materials = False
Options.import_textures = False
Options.automated_import_should_detect_type = True


Tasks: List[unreal.AssetImportTask] = []

for InputFilePath in AssetsToImport:
    Task = unreal.AssetImportTask()
    Task.automated = True
    Task.destination_path = DestinationPath
    Task.destination_name = InputFilePath.stem
    Task.filename = str(InputFilePath)
    Task.replace_existing = True
    Task.save = True
    Task.options = Options


    Tasks.append(Task)

unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks(Tasks)

for Task in Tasks:
    for Path in Task.imported_object_paths:
        print(f"Imported{Path}")