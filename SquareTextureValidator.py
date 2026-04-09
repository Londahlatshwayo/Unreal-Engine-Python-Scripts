import unreal
from unreal import Object, DataValidationResult

@unreal.uclass()
class SquareTextureValidator(unreal.EditorValidatorBase):
    def __init__(self, *arg, **kwargs):
        super().__init__(*arg, **kwargs)


    @unreal.ufunction(override=True)
    def CanValidateAsset(self, asset):
        return isinstance(asset, unreal.Texture2D) 


    @unreal.ufunction(override=True)
    def ValidateLoadedAsset(self, asset: unreal.Texture2D) -> DataValidationResult:
        if not asset.blueprint_get_size_x() == asset.blueprint_get_size_y():
            self.asset_fails(asset, unreal.Text("TEXTURE IS NOT SQUARE. IMPORT SQUARE TEXTURE."))
            return unreal.DataValidationResult.INVALID
        
        return unreal.DataValidationResult.VALID
    

def RegisterTextureValidators():
    EditorValidatorSubsystem = unreal.get_editor_subsystem(unreal.EditorValidatorSubsystem)
    SquareValidator = SquareTextureValidator()
    EditorValidatorSubsystem.add_validator(SquareValidator)



RegisterTextureValidators()