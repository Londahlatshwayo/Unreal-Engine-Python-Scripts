import unreal
from unreal import Object, DataValidationResult

@unreal.uclass()
class PowerOfTwoValidator(unreal.EditorValidatorBase):
    def __init__(self, *arg, **kwargs):
        super().__init__(*arg, **kwargs)


    @unreal.ufunction(override=True)
    def CanValidateAsset(self, asset):
        return isinstance(asset, unreal.Texture2D) 


    @unreal.ufunction(override=True)
    def ValidateLoadedAsset(self, asset: unreal.Texture2D) -> DataValidationResult:
        ValidSizes = (128, 256, 512, 1024, 2048, 4096)
        if not asset.blueprint_get_size_x() not in ValidSizes or asset.blueprint_get_size_y() not in ValidSizes:
            self.asset_fails(asset, unreal.Text(f"TEXTURE SIZE IS NOT VALID. IMPORT SIZES OF {ValidSizes}"))
            return unreal.DataValidationResult.INVALID
        
        #if asset.blueprint_get_size_x & asset.blueprint_get_size_y:
            #CompressTextureSize = ValidSizes/2
        
        return unreal.DataValidationResult.VALID


def RegisterTextureValidators():
    EditorValidatorSubsystem = unreal.get_editor_subsystem(unreal.EditorValidatorSubsystem)
    PowerValidator = PowerOfTwoValidator()
    EditorValidatorSubsystem.add_validator(PowerValidator)



RegisterTextureValidators()