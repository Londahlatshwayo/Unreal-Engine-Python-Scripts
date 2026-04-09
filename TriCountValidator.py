import unreal
from unreal import Object, DataValidationResult


HeroPropTriCountMax = 5000

@unreal.uclass()
class HeroPropTriangleCountValidator(unreal.EditorValidatorBase):
    def __init__(self, *arg, **kwargs):
        super().__init__(*arg, **kwargs)


    @unreal.ufunction(override=True)
    def CanValidateAsset(self, asset):
        return isinstance(asset, (unreal.StaticMesh, unreal.SkeletalMesh)) 


    @unreal.ufunction(override=True)
    def ValidateLoadedAsset(self, asset: unreal.Object) -> DataValidationResult:
        CorrectPath = "".join(asset.get_path_name().split(".")[:-1])
        TagValues = unreal.EditorAssetLibrary.get_tag_values(CorrectPath)
        if "Tri Count" not in TagValues:
            self.asset_warning(asset, unreal.Text("Could not validate asset TRI COUNT. TRIANGLES tag is not available"))
            return unreal.DataValidationResult.NOT_VALIDATED
        

        TriangleCount = int(TagValues[unreal.Name("TRIANGLES")])
        if TriangleCount > HeroPropTriCountMax:
            self.asset_fails(asset, unreal.Text(f"Asset has TOO MANY TRIANGLES: {TriangleCount}. Limit is {HeroPropTriCountMax}"))

        return unreal.DataValidationResult.VALID



def RegisterTextureValidators():
    EditorValidatorSubsystem = unreal.get_editor_subsystem(unreal.EditorValidatorSubsystem)
    TriCountValidator = HeroPropTriangleCountValidator()
    EditorValidatorSubsystem.add_validator(TriCountValidator)



RegisterTextureValidators()