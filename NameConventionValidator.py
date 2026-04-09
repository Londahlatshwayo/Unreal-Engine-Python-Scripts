import unreal
from unreal import Object, DataValidationResult

@unreal.uclass()
class AssetPrefixValidator(unreal.EditorValidatorBase):
    def __init__(self, *arg, **kwargs):
        super().__init__(*arg, **kwargs)


    @unreal.ufunction(override=True)
    def CanValidateAsset(self, asset):

        return isinstance(asset, (unreal.Texture, unreal.Material, unreal.MaterialInstance, unreal.Blueprint)) 


    @unreal.ufunction(override=True)
    def ValidateLoadedAsset(self, asset: Object) -> DataValidationResult:

        Name = str(asset.get_fname())
        Message = "NAME SHOULD START WITH "

        match asset.__class__:

            #Texture prefix T_
            case unreal.Texture:
                if Name.startswith("T_"):
                    return unreal.DataValidationResult.VALID
                Message += "T_"

            #Material prefix M_
            case unreal.Material:
                if Name.startswith("M_"):
                    return unreal.DataValidationResult.VALID
                Message += "M_"

            #Material Instance prefix MI_
            case unreal.MaterialInstance:
                if Name.startswith("MI_"):
                    return unreal.DataValidationResult.VALID
                Message += "MI_"
                
            #Blueprint prefix BP_
            case unreal.Blueprint:
                if Name.startswith("BP_"):
                    return unreal.DataValidationResult.VALID
                Message += "BP_"    
        
        self.asset_warning(asset, unreal.Text(Message))
        return unreal.DataValidationResult.VALID


def RegisterAssetPrefixValidator():
    EditorValidatorSubsystem = unreal.get_editor_subsystem(unreal.EditorValidatorSubsystem)
    Validator = AssetPrefixValidator()
    EditorValidatorSubsystem.add_validator(Validator)