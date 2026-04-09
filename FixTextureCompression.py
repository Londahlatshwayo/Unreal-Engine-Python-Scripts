import unreal

EditorAssetLibrary = unreal.EditorAssetLibrary()


#Substance & Unreal suffixes (Packed Maps) dictionary
CompressionMapping = {
"_BaseColor": unreal.TextureCompressionSettings.TC_DEFAULT,
"_Normal": unreal.TextureCompressionSettings.TC_NORMALMAP,
"_OcclusionRoughnessMetallic": unreal.TextureCompressionSettings.TC_DEFAULT,
"_Emissive": unreal.TextureCompressionSettings.TC_DEFAULT,
}


#Assets to be compressed according to asset path variable
AssetPathList = EditorAssetLibrary.list_assets("/Game/PythonScriptExperiments")

#Function that validates imported/loaded asset and runs compression according to suffixes & their respective compression mapping
def ValidateCompressionSettings(Directory:str, apply_fix: bool = True):
   for AssetPath in AssetPathList:
      Texture = EditorAssetLibrary.load_asset(AssetPath)

      if not isinstance(Texture, unreal.Texture2D):
         continue

# Variable Name/NameMatch for compression mapping suffixes & for loop to iterate through them
      Name = str(Texture.get_fname())
      NameMatch = False
      CorrectCompression = None

      for Suffix in CompressionMapping.keys():
          if Name.endswith(Suffix):
              NameMatch = True
              CorrectCompression = CompressionMapping[Suffix]
              break
          
      if not NameMatch:
          continue
      

   #MaxTextureSize = Texture.get_editor_property("")
   CurrentCompression = Texture.get_editor_property("compression_settings")
   if CurrentCompression != CorrectCompression:
         print(f"Wrong compression settings on: {AssetPath}")
         if apply_fix:
             print(f"{AssetPath} compression was set to {str(CorrectCompression)}")
         Texture.set_editor_property(name ="compression_settings", value = CorrectCompression)


if __name__ == "__main__":
    ValidateCompressionSettings(Directory = "/Game/PythonScriptExperiments")