import unreal


def ListMenu(num = 1000):


    MenuList = set()

    for i in range(num):
        obj = unreal.find_object(None, "/Engine/Transient.ToolMenus_0:RegisteredMenu_%s" % i)
        if not obj:
            obj = unreal.find_object(None, f"/Engine/Transient.ToolMenus_0:ToolMenu_{i}")

            if not obj:
                continue

        MenuName = str(obj.menu_name)
        if MenuName == "None":
            continue

        MenuList.add(MenuName)

    return list(MenuList)


print(ListMenu())



#Code for adding sub menu through UE's console

#Menus = unreal.ToolMenus.get()
#MainMenu = Menus.find_menu("LevelEditor.MainMenu")
#CustomMenu = MainMenu.add_sub_menu("Custom Menu", "Python Automation", "Menu Name", "Custom Scripts")
#Menus.refresh_all_widgets()
#@unreal.uclass()

#@unreal.uclass()
#class MyScriptObject(unreal.ToolMenuEntryScript):
    #@unreal.ufunction(override = True)
    #def execute(self, context):
        #print("SCRIPT EXECUTED")

#EditMenu = Menus.find_menu("LevelEditor.MainMenu.Edit")
#ScriptObject = MyScriptObject()
#ScriptObject.init_entry(
    #owner_name = EditMenu.menu_name,
    #menu = EditMenu.menu_name,
    #section = "EditMain",
    #name = "Python Automation Scripts",
    #label = "Python Automation Scripts",
    #tool_tip = "Custom Script Entry"
#)

#ScriptObject.register_menu_entry(